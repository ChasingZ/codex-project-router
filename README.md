<p align="center">
  <img src="assets/router.svg" width="100%" alt="Project-Router 2.0 · Codex Skill · 按任务分工，按需求验收。">
</p>

<p align="center">
  <strong><a href="https://github.com/ChasingZ/codex-project-router/releases/download/v2.0.0/project-router-2.0.0.zip">下载 Skill ↓</a></strong>　 ·　 <a href="skills/project-router/SKILL.md">阅读规则</a>　 ·　 <a href="assets/architecture.png">架构全图</a>　 ·　 <a href="LICENSE">MIT</a>
</p>

**Project-Router 帮 Codex 判断什么时候值得分工。** 小修由主对话直接完成。碰到跨模块问题，先划清各自能改的文件，再按需并行开发、独立复核。最后，主对话回到用户发现问题的地方，验证修复是否生效。

## 快速开始

[下载安装包](https://github.com/ChasingZ/codex-project-router/releases/download/v2.0.0/project-router-2.0.0.zip)，解压后把整个 `project-router` 文件夹放进项目的 `.agents/skills/` 目录。确认文件位于 `.agents/skills/project-router/SKILL.md`，然后在 Codex 里试一句：

```text
$project-router 订单列表和导出结果不一致。先复现，再决定是否分工。
修复后用同一批订单验证两个入口，告诉我哪些情况测过了。
```

## 同一个问题，三种处理方式

| 现场情况 | Codex 怎么做 | 怎么验收 |
| :--- | :--- | :--- |
| **导出函数漏了筛选** | 主对话直接复用列表的筛选逻辑 | 逐行比对订单号与顺序 |
| **前后端各有一套规则** | 统一接口后分工，由未参与实现的代理复核 | 用同一组条件检查页面、接口和导出文件 |
| **同一问题修了两次仍失败** | 保留最小复现，换用更强模型或独立复核 | 重跑最初失败的操作，说明前后差异 |

模型和并发数量取决于当前环境。没有可用子代理时，主对话按顺序完成任务并补充测试。

## 动手试一次

筛选「已完成」后，列表里只有两笔订单。导出的 CSV 多出了一笔。更容易漏掉的是，**即使列表为空，导出文件里仍然有三笔订单**。

```diff
  订单号,状态
  101,已完成
- 102,待处理
  103,已完成
```

<details>
<summary><strong>运行练习，看看 Codex 能否通过全部 4 组检查</strong></summary>

[下载完整仓库](https://github.com/ChasingZ/codex-project-router/archive/refs/heads/main.zip)，解压后在仓库根目录安装上面的 Skill。练习只需要 Python 3。

```sh
python examples/export.py
python examples/check.py
```

初始版本只有「全部」通过。把下面这段话发给 Codex，再运行一次检查。

```text
$project-router 修复 examples/export.py 的导出错误。保持检查脚本不变，
运行 python examples/check.py，说明修复前后每组结果的变化。
```

| 筛选 | 原始导出条数 | 正确结果 |
| --- | ---: | --- |
| 已完成 | 3 | 101、103 |
| 全部 | 3 | 101、102、103 |
| 已取消 | 3 | 仅保留表头 |
| 待处理 | 3 | 102 |

运行 `python examples/check.py --reference` 可以单独查看参考实现的结果。验收自己的修改时，请去掉 `--reference`。

</details>

<details>
<summary><strong>长任务中断或无人干预实验失败时，怎么处理？</strong></summary>

**长任务**会分阶段记录已验证的产物、未解决的依赖和恢复点，方便中断后继续。

**无人干预实验**由应用自主运行。正式启动后代理停止参与。若实验失败，保留首次运行记录，在隔离副本中排查。

</details>

---

[版本记录](https://github.com/ChasingZ/codex-project-router/releases) · [反馈问题](https://github.com/ChasingZ/codex-project-router/issues) · [Codex Skills 文档](https://learn.chatgpt.com/docs/build-skills)
