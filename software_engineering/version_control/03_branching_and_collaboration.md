# 分支与协作

## 一句话解释

分支让你可以在不影响主线的情况下尝试新功能，多人协作时也常用分支隔离各自工作。

## 分支尝试

假设你想新增 `Trie` 数据结构：

```bash
git switch -c feature/trie
# 修改 data_structures/trie.py 和 tests/test_data_structures.py
python3 -m unittest tests.test_data_structures
git add data_structures/trie.py tests/test_data_structures.py
git commit -m "Add trie data structure"
```

测试通过后再合并回主线：

```bash
git switch main
git merge feature/trie
```

## 多人协作基本流程

1. 拉取最新代码。
2. 新建功能分支。
3. 修改代码并本地测试。
4. 提交 commit。
5. 推送分支到远程。
6. 发起 Pull Request 或 Merge Request。
7. 代码评审。
8. 合并到主线。

## 常见概念

| 概念 | 说明 |
|---|---|
| branch | 分支，用来隔离开发线。 |
| merge | 合并，把一个分支的修改整合进另一个分支。 |
| conflict | 冲突，通常是多人改了同一段代码。 |
| pull request | 请求把自己的分支合并到目标分支。 |
| code review | 其他人检查你的修改。 |

## 常见误区

- 分支不是文件夹复制，而是 Git 中的提交指针。
- 冲突不是 Git 坏了，而是 Git 无法自动判断应该保留哪一份修改。
- 协作不只是 push 代码，还包括测试、评审和清晰提交信息。
