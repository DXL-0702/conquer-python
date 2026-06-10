# Git 与非 Git 操作辨析

## 一句话解释

Git 负责版本控制，不负责执行 Python 语言逻辑或替你完成软件设计。

## 辨析表

| 场景 | 是否 Git 负责 | 应该用什么 |
|---|---:|---|
| 查看哪些文件被修改 | 是 | `git status` |
| 查看代码差异 | 是 | `git diff` |
| 保存一次版本历史 | 是 | `git commit` |
| 创建实验分支 | 是 | `git switch -c` |
| 合并功能分支 | 是 | `git merge` |
| 遍历 Python set | 否 | `for item in my_set` |
| 排序 Python list | 否 | `sorted(values)` |
| 运行单元测试 | 否 | `python3 -m unittest` |
| 安装依赖 | 否 | `pip` 或其他包管理器 |
| 画 UML 图 | 否 | Mermaid、PlantUML 或建模工具 |
| 优化 SQL 查询 | 否 | 数据库和 SQL 工具 |

## 常见考点

- Git 的核心用途包括分支尝试、错误追踪、协同编辑。
- Python 集合遍历与 Git 无关。
- GitHub 不是 Git 本身。
- `commit` 不等于 `push`。
