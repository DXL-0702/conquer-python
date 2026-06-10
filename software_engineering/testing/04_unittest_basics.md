# Python unittest 基础

## 一句话解释

`unittest` 是 Python 标准库里的测试框架，可以用来组织测试类、测试方法和断言。

## 基本结构

```python
import unittest

class MyTests(unittest.TestCase):
    def test_something(self) -> None:
        self.assertEqual(1 + 1, 2)

if __name__ == "__main__":
    unittest.main()
```

## 常用断言

| 断言 | 含义 |
|---|---|
| `assertEqual(a, b)` | 判断 `a == b` |
| `assertTrue(value)` | 判断值为真 |
| `assertFalse(value)` | 判断值为假 |
| `assertIn(a, b)` | 判断 `a in b` |
| `assertRaises(Error)` | 判断代码会抛出指定异常 |

## 异常测试

```python
with self.assertRaises(ValueError):
    account.withdraw(200)
```

这表示：这段代码必须抛出 `ValueError`，否则测试失败。

## 运行本目录示例

```bash
python3 -m unittest software_engineering.testing.test_bank_account
```

## 常见误区

- 测试方法名必须以 `test_` 开头，否则 `unittest` 默认不会发现它。
- 测试文件能运行不代表测试充分，还要看覆盖了哪些场景。
- 异常路径也应该测试，不能只测正常流程。
