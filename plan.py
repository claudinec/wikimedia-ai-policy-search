"""Prepare review lists from saved inputs. No network requests or coverage claims."""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import re
import sys


SPECIALS = {
    "betawikiversity": "wikiversity",
    "commonswiki": "commons",
    "metawiki": "meta",
    "sourceswiki": "wikisource",
    "specieswiki": "wikispecies",
    "wikidatawiki": "wikidata",
}
EXCLUDED = {"abstractwiki", "incubatorwiki", "wikifunctionswiki"}


def catalogue_review(revision):
    """Conservative list of literal links for reconciliation with rendered Meta."""
    section = "Lead"
    links = []
    source = revision["slots"]["main"]["content"]
    for number, line in enumerate(source.splitlines(), 1):
        heading = re.fullmatch(r"(={2,})\s*(.*?)\s*\1\s*", line)
        if heading:
            section = heading[2]
        for match in re.finditer(r"\[\[([^|\]\n]+)|\[(https?://[^\s\]]+)", line):
            target = (match[1] or match[2]).strip()
            links.append({"section": section, "line": number, "target": target})
    if not links:
        raise ValueError("No catalogue links found. Check the input revision.")
    return {"revision": revision["revid"], "links_to_reconcile": links}


def inventory(snapshot):
    if "continue" in snapshot or "error" in snapshot:
        raise ValueError("Need a complete SiteMatrix response")
    matrix = snapshot["sitematrix"]
    sites, excluded = {}, {}

    def add(site, family, language):
        key = site["dbname"]
        if not key or key in sites or key in excluded:
            raise ValueError(f"Missing or duplicate database name: {key!r}")
        # SiteMatrix flags may be empty strings in formatversion 1.
        reasons = [flag for flag in ("closed", "private") if flag in site]
        if key in EXCLUDED or not family:
            reasons.append("outside discovery scope")
        if reasons:
            excluded[key] = reasons
        else:
            sites[key] = dict(dbname=key, family=family, language=language, url=site["url"])

    for key, group in matrix.items():
        if key.isdecimal():
            for site in group["site"]:
                family = "wikipedia" if site["code"] == "wiki" else site["code"]
                add(site, family, group["code"])
    for site in matrix["specials"]:
        add(site, SPECIALS.get(site["dbname"]), site.get("lang"))
    if len(sites) + len(excluded) != matrix["count"]:
        raise ValueError("SiteMatrix count mismatch")
    return sites, excluded


def batches(sites, size):
    """Space members of each family evenly across the cycle, breaking ties by ID."""
    families = defaultdict(list)
    for dbname in sorted(sites):
        families[sites[dbname]["family"]].append(dbname)
    order = sorted(
        (Fraction(2 * i + 1, 2 * len(group)), dbname)
        for group in families.values()
        for i, dbname in enumerate(group)
    )
    return [[key for _, key in order[i:i + size]] for i in range(0, len(order), size)]


def discovery(snapshot, previous, size):
    if size < 1:
        raise ValueError("Batch size must be positive")
    sites, excluded = inventory(snapshot)
    prior = {s["dbname"] for s in previous["sites"]}
    if len(prior) != len(previous["sites"]) or len(prior) != previous.get("eligible_sites", len(prior)):
        raise ValueError("Prior scope count mismatch")
    return {
        "sites": sites,
        "excluded": excluded,
        "previously_selected_now_ineligible_or_missing": sorted(prior - sites.keys()),
        "expansion": batches({k: v for k, v in sites.items() if k not in prior}, size),
        "previously_selected": batches({k: v for k, v in sites.items() if k in prior}, size),
    }


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="contains catalogue.json and sitematrix.json")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--index-only", action="store_true", help="only need catalogue.json")
    mode.add_argument("--previous-scope", type=Path, help="prior selection, never completion")
    parser.add_argument("--batch-size", type=int, default=25)
    args = parser.parse_args()
    try:
        page, = read(args.directory / "catalogue.json")["query"]["pages"]
        revision, = page["revisions"]
        plan = {"catalogue": catalogue_review(revision)}
        if not args.index_only:
            prior = read(args.previous_scope) if args.previous_scope else {"sites": []}
            plan["discovery"] = discovery(
                read(args.directory / "sitematrix.json"), prior, args.batch_size
            )
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    json.dump(plan, sys.stdout, ensure_ascii=False, indent=2, sort_keys=True)
    print()


if __name__ == "__main__":
    main()
