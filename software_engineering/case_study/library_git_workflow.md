# 图书馆系统 Git 工作流

## 场景

任务：给图书馆系统增加“逾期罚金”功能。

## 推荐流程

```bash
git status
git switch -c feature/late-fee
```

修改代码：

```text
projects/library_system.py
tests/test_library_system.py
```

运行测试：

```bash
python3 -m unittest discover -s tests
```

查看修改：

```bash
git diff
```

提交：

```bash
git add projects/library_system.py tests/test_library_system.py
git commit -m "Add late fee calculation"
```

合并：

```bash
git switch main
git merge feature/late-fee
```

## 这个流程体现了什么

| Git 用途 | 体现 |
|---|---|
| 分支尝试 | 在 `feature/late-fee` 上开发，不影响主线。 |
| 错误追踪 | commit 记录每次修改历史。 |
| 协同编辑 | 分支可以提交给其他人评审。 |
| 回归验证 | 合并前运行测试，确认旧功能不坏。 |

## 与 Git 无关的操作

- 计算逾期天数。
- 遍历会员借阅列表。
- 判断罚金金额。
- 运行 Python 代码。

这些属于程序逻辑或测试工具，不是 Git 的职责。
