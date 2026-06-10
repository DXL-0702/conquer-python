# Git 基础工作流

## 一句话解释

Git 的基础工作流是：在工作区修改文件，用 `git add` 放入暂存区，再用 `git commit` 保存到本地仓库。

## 三个区域

```text
工作区 working tree
    |
    | git add
    v
暂存区 staging area
    |
    | git commit
    v
本地仓库 repository
```

## 常用命令

| 命令 | 作用 |
|---|---|
| `git status` | 查看当前文件状态。 |
| `git diff` | 查看尚未暂存的修改。 |
| `git add file.py` | 把修改加入暂存区。 |
| `git commit -m "message"` | 创建一次本地提交。 |
| `git log` | 查看提交历史。 |
| `git restore file.py` | 恢复工作区文件。 |

## 示例流程

```bash
git status
git diff
git add data_structures/heap.py
git commit -m "Add min heap data structure"
git log --oneline
```

## 常见误区

- `git add` 不是提交，只是放入暂存区。
- `git commit` 是本地提交，不会自动上传远程。
- `git push` 才是把本地提交推送到远程仓库。
- `git status` 只查看状态，不会修改文件。
