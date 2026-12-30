"""Offline regression tests. Fixtures contain no local collection data."""

from itertools import chain
import unittest

import plan


def site(key, **kwargs):
    return dict(dbname=key, code="wiki", url=f"https://{key}.example.org", **kwargs)


def matrix():
    return {"sitematrix": {
        "count": 8,
        "0": {"code": "bg", "site": [site("bgwiki"), site("bgwikibooks") | {"code": "wikibooks"}]},
        "1": {"code": "aa", "site": [site("aawiki", closed=""), site("private", private=True)]},
        "specials": [site("sourceswiki"), site("testwiki"), site("abstractwiki"), site("metawiki")],
    }}


class PlanningTests(unittest.TestCase):
    def test_indexed_parents_without_keyword_search(self):
        essay = "bg:Уикипедия:Използване на изкуствен интелект"
        draft = "bg:Уикипедия:Асистенти с изкуствен интелект"
        source = (
            "===Wikipedia===\n"
            f"| {{{{lang|bg|[[{essay}|Essay]]}}}}\n"
            f"| [[{draft}]]\n"
            "==Talk page comments==\n"
            "| [[xx:Rule#A]] and [[xx:Rule#B]]\n"
            "==Images and media==\n"
            "| [[xx:Rule#A]]"
        )
        checklist = plan.catalogue_review({"revid": 1, "slots": {"main": {"content": source}}})
        self.assertEqual(
            [(link["section"], link["target"]) for link in checklist["links_to_reconcile"]],
            [("Wikipedia", essay), ("Wikipedia", draft), ("Talk page comments", "xx:Rule#A"),
             ("Talk page comments", "xx:Rule#B"), ("Images and media", "xx:Rule#A")],
        )

    def test_selection_is_not_completion(self):
        prior = {"sites": [{"dbname": "bgwiki"}, {"dbname": "aawiki"}]}
        result = plan.discovery(matrix(), prior, 2)
        self.assertEqual(result["previously_selected"], [["bgwiki"]])
        self.assertEqual(result["previously_selected_now_ineligible_or_missing"], ["aawiki"])
        self.assertCountEqual(chain.from_iterable(result["expansion"]),
                              ["bgwikibooks", "sourceswiki", "metawiki"])
        self.assertEqual(set(result["excluded"]), {"aawiki", "private", "testwiki", "abstractwiki"})
        self.assertEqual(result["sites"]["sourceswiki"]["family"], "wikisource")

    def test_repeatable_mixed_batches(self):
        sites = {str(i): {"family": i % 2} for i in range(11)}
        groups = plan.batches(sites, 4)
        self.assertEqual(groups, plan.batches(dict(reversed(sites.items())), 4))
        self.assertEqual(list(map(len, groups)), [4, 4, 3])
        self.assertCountEqual(chain.from_iterable(groups), sites.keys())
        for group in groups:
            self.assertEqual({sites[k]["family"] for k in group}, {0, 1})

    def test_incomplete_or_duplicate_input(self):
        with self.assertRaises(ValueError):
            plan.inventory(matrix() | {"continue": {"smcontinue": "next"}})
        snapshot = matrix()
        snapshot["sitematrix"]["count"] += 1
        with self.assertRaises(ValueError):
            plan.inventory(snapshot)
        snapshot["sitematrix"]["specials"].append(site("bgwiki"))
        with self.assertRaises(ValueError):
            plan.inventory(snapshot)
        with self.assertRaises(ValueError):
            plan.discovery(matrix(), {"sites": []}, 0)
