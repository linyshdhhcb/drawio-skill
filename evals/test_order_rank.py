import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/order_rank.py"


class RankTests(unittest.TestCase):
    def invoke(self, raw):
        return subprocess.run([sys.executable, str(SCRIPT)], input=raw, capture_output=True)

    def test_orders(self):
        for order in itertools.permutations("xyz"):
            obj = dict(fixed=list("abc"), free=order, edges=["ax", "by", "cz", "ax"])
            obj["edges"] = list(map(list, obj["edges"]))
            result = json.loads(self.invoke(json.dumps(obj).encode()).stdout)
            self.assertEqual(result["free"], list("xyz"))
            self.assertEqual(result["after"], 0)
            self.assertEqual(result["before"], sum(a > b for a, b in itertools.combinations(order, 2)))

    def test_shared_endpoints(self):
        obj = dict(fixed=["a", "b"], free=["y", "x"],
                   edges=[list(e) for e in ("ax", "ay", "bx", "by")])
        result = json.loads(self.invoke(json.dumps(obj).encode()).stdout)
        self.assertEqual(result, {"before": 1, "after": 1, "free": ["y", "x"]})

    def test_rejected(self):
        for raw in [b"null", b"{" , b" " * 65537, b'{"fixed":["a"],"free":["a"],"edges":[]}',
                    b'{"fixed":["a"],"free":["b"],"edges":[["a","c"]]}',
                    json.dumps(dict(fixed=["a"], free=list("bcdefghijklmn"), edges=[])).encode()]:
            result = self.invoke(raw)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
