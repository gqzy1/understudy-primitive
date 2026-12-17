"""Offline GenVM boundary and solver checks. Run python3 test.py."""
import sys
from types import SimpleNamespace as NS, ModuleType
from itertools import product, combinations
import json
import unittest
from unittest.mock import patch


class Return:
    def __init__(self, value):
        self.calldata = value


def vote(leader, validator):
    value = leader()
    if validator(Exception()) or not validator(Return(value)):
        raise ValueError("disagreement")
    return value


sdk = ModuleType("genlayer")
sdk.TreeMap = dict
sdk.gl = NS(Contract=object, message=NS(sender_address="owner"),
            public=NS(view=lambda f: f, write=lambda f: f),
            vm=NS(Return=Return, run_nondet_unsafe=vote), nondet=NS())
with patch.dict(sys.modules, {"genlayer": sdk}):
    import contract as c


sample = {"roles":["Ada","Bo","Cy"],"scenes":["Ada and Bo enter together.","Bo joins Cy on stage. Ada is absent.","Ada stands beside Cy."],"gap":0}
rows = [["Bo","Ada"],["Cy","Bo"],["Ada","Cy"]]


class Tests(unittest.TestCase):
    def setUp(self):
        self.app = c.Understudy()
        self.app.records = {}
        sdk.gl.message.sender_address = "owner"

    def send(self, first, second):
        replies = iter([first, second])
        sdk.gl.nondet.exec_prompt = lambda *a, **k: {"rows": next(replies)}
        self.app.plan("demo1", json.dumps(sample))

    def test_disagreement(self):
        with self.assertRaises(ValueError):
            self.send(rows, rows[::-1])
        self.assertFalse(self.app.records)

    def test_malformed(self):
        for bad in [None, [], [None]*len(rows), [["Ada","Ada"]]*3]:
            with self.assertRaises(Exception):
                self.send(bad, bad)
            self.assertFalse(self.app.records)

    def test_record(self):
        self.send(rows, [r[::-1] for r in rows])
        result = json.loads(self.app.get("OWNER", "demo1"))["result"]
        self.assertEqual(result["actors"], 3)
        with self.assertRaises(Exception):
            self.send(rows, rows)
        sdk.gl.message.sender_address = "other"
        self.assertEqual(self.app.get("other", "demo1"), "")
        self.send(rows, rows)
        self.assertEqual(len(self.app.records), 2)

    def test_small_plays(self):
        roles = list("ABCD")
        pairs = list(combinations(roles, 2))
        for mask in range(64):
            scenes = [[r] for r in roles] + [p for i,p in enumerate(pairs) if mask >> i & 1]
            for gap in range(4):
                r = c.cast({"roles": roles, "gap": gap}, scenes)
                def valid(m):
                    return all(len({m[a] for a in group}) == len(group)
                               for group in groups)
                groups = [set().union(*scenes[i:i+gap+1]) for i in range(len(scenes))]
                self.assertTrue(valid(r["cast"]))
                self.assertFalse(any(valid(dict(zip(roles, seq))) for seq in
                                     product(range(r["actors"]-1), repeat=4)))


if __name__ == "__main__":
    unittest.main()
