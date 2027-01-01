import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/reference_router.py"


class RoutingTests(unittest.TestCase):
    def invoke(self, *args, notes=None, ok=True):
        proc = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT), *args],
                              cwd=SCRIPT.parent, input=json.dumps(notes).encode(), capture_output=True)
        self.assertEqual(proc.returncode == 0, ok, proc.stderr)
        if not ok:
            self.assertFalse(proc.stdout)
        return proc.stdout

    def test_catalog(self):
        self.assertIn(b"reference pairs checked", self.invoke("--check"))

    def test_same_topic_different_goals(self):
        for prompt, first in [("锁升级流程图", "sync8-01"), ("锁升级状态图", "13"),
                              ("锁升级时序图", "sync8-05"), ("不要流程图，画时序图", "03"),
                              ("画对象头内存布局图", "07"), ("YouTube整体架构图", "youtube"),
                              ("美团外卖架构图", "waimai-v3"), ("双可用区部署图", "zones")]:
            with self.subTest(prompt=prompt):
                result = json.loads(self.invoke(prompt))
                self.assertEqual(result["ids"][0], first)
                self.assertEqual(len(result["references"]), 3)

    def test_jvm_references(self):
        cases = [
            ("JDK1.8 synchronized 加锁流程图", "sync8-01"),
            ("synchronized 偏向锁撤销流程图", "sync8-02"),
            ("ObjectMonitor 膨胀和自旋流程图", "sync8-03"),
            ("synchronized 解锁流程图", "sync8-04"),
            ("Object.wait() 过程", "sync8-04"),
            ("synchronized 两线程竞争时序图", "sync8-05"),
            ("synchronized 对象头内存布局", "07"),
            ("参考图 106 画锁升级流程图", "106"),
        ]
        for prompt, first in cases:
            with self.subTest(prompt=prompt):
                self.assertEqual(json.loads(self.invoke(prompt))["ids"][0], first)
        result = json.loads(self.invoke("synchronized 的 wait 和 notify 流程图"))
        self.assertEqual(result["ids"], ["sync8-04", "sync8-03", "sync8-05"])
        for prompt in ("两个线程的数据库交互时序图", "解锁手机流程图"):
            self.assertFalse(any(k.startswith("sync8-") for k in json.loads(self.invoke(prompt))["ids"]))

    def test_scope(self):
        for prompt in ["架构图只改颜色", "仅导出 PNG", "局部修改流程图"]:
            self.assertEqual(json.loads(self.invoke(prompt))["mode"], "preserve")
        self.assertEqual(json.loads(self.invoke("未知题材xyz"))["mode"], "manual")
        self.assertTrue(json.loads(self.invoke("订单ER图"))["partial"])
        self.assertEqual(json.loads(self.invoke("参考图 143 画架构图"))["ids"][0], "143")
        self.assertIn("13", json.loads(self.invoke("画流程图和状态图"))["ids"])

    def test_review(self):
        args = ["--ids", "106"]
        ref = json.loads(self.invoke(*args))["references"][0]
        notes = {"106": {"pair": ref["pair"], "seen": "两次二分", "adapt": "增加回边"}}
        self.invoke(*args, "--review", notes=notes)
        for bad in [{}, {"106": {}}, {"106": dict(notes["106"], pair="old")},
                    {"106": dict(notes["106"], seen=" ")}]:
            self.invoke(*args, "--review", notes=bad, ok=False)

    def test_rejected(self):
        for args in [["--ids", "../SKILL"], ["--ids", "13", "13"],
                     ["--ids", "999"], ["x" * 4097], ["流程图", "--limit", "5"]]:
            self.invoke(*args, ok=False)


if __name__ == "__main__":
    unittest.main()
