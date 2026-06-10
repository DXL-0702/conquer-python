# 设计模式

设计模式不是固定模板，而是反复出现的对象协作方式。学习时建议关注三个问题：它解决什么变化点、它引入了哪些角色、它的代价是什么。

## 创建型

- `creational/factory_method.py`：把对象创建延迟给工厂函数或工厂类
- `creational/builder.py`：分步骤构建复杂对象
- `creational/singleton.py`：控制实例数量，Python 中更常用模块级对象替代

## 结构型

- `structural/adapter.py`：转换接口，让不兼容对象协作
- `structural/decorator.py`：运行时叠加能力
- `structural/facade.py`：用统一入口隐藏复杂子系统

## 行为型

- `behavioral/strategy.py`：把可替换算法封装成策略
- `behavioral/observer.py`：发布订阅式通知
- `behavioral/command.py`：把操作封装成对象，支持撤销
