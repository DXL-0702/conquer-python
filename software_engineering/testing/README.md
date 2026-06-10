# 软件测试

测试模块关注一个核心问题：软件写出来之后，如何验证它的行为符合需求，并尽早发现缺陷。

## 学习目标

- 理解测试的核心目标和非测试目标。
- 区分测试、调试、重构。
- 理解单元测试、集成测试、系统测试、验收测试和回归测试。
- 掌握等价类、边界值、异常路径等基础测试设计方法。
- 能使用 Python 标准库 `unittest` 写简单测试。

## 文件说明

| 文件 | 内容 |
|---|---|
| `01_testing_purpose.md` | 测试目的和常见误区 |
| `02_test_levels.md` | 测试层级 |
| `03_test_design_methods.md` | 测试设计方法 |
| `04_unittest_basics.md` | Python `unittest` 基础 |
| `bank_account.py` | 被测试的账户类 |
| `test_bank_account.py` | 针对账户类的单元测试 |
| `quiz.md` | 自测题 |

## 快速运行

从仓库根目录执行：

```bash
python3 -m unittest software_engineering.testing.test_bank_account
```

这个测试示例只使用标准库，不需要安装额外依赖。
