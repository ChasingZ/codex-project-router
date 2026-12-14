"""Run from the repo root with python examples/check.py."""
import csv
import io
import sys
from export import export, visible

reference = "--reference" in sys.argv
if reference:
    import export as demo
    def export(status):
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["订单号", "状态"])
        writer.writerows(demo.visible(status))
        return output.getvalue()

fail = 0
for status, ids in [("已完成", [101, 103]), ("", [101, 102, 103]), ("已取消", []), ("待处理", [102])]:
    rows = list(csv.reader(io.StringIO(export(status))))
    expected = [["订单号", "状态"]] + [[str(i), s] for i, s in [(101,"已完成"),(102,"待处理"),(103,"已完成")] if i in ids]
    ok = rows == expected and list(visible(status)) == [(int(i), s) for i, s in expected[1:]]
    print("PASS" if ok else "FAIL", status or "全部", rows)
    fail += int(not ok)
sys.exit(int(bool(fail)))
