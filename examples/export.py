"""故意保留一个导出错误，供 Codex 练习。运行 python examples/export.py"""
import csv
import io

orders = [(101, "已完成"), (102, "待处理"), (103, "已完成")]

def visible(status):
    return [row for row in orders if not status or row[1] == status]

def export(status):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["订单号", "状态"])
    writer.writerows(orders)
    return output.getvalue()

if __name__ == "__main__":
    for status in ("已完成", "", "已取消"):
        rows = list(csv.reader(io.StringIO(export(status))))
        print(status or "全部", "列表", len(visible(status)), "导出", len(rows) - 1)
