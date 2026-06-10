# UML 图

## 一句话解释

UML 图用统一的图形语言表达软件系统的结构和行为；不同图关注不同角度。

## 用例图

用例图关注：谁使用系统，以及他们想完成什么目标。

```mermaid
flowchart LR
    Member[会员]
    Librarian[管理员]

    Borrow((借书))
    Return((还书))
    Register((注册会员))
    AddBook((添加图书))

    Member --> Borrow
    Member --> Return
    Librarian --> Register
    Librarian --> AddBook
```

注意：Actor 不是类，用例也不是函数。用例图是外部视角。

## 类图

类图关注：类、属性、方法和类之间的静态关系。

```mermaid
classDiagram
    class Library {
        books
        members
        add_book(book)
        register_member(member)
        borrow_book(member_id, isbn)
        return_book(member_id, isbn)
    }

    class Book {
        isbn
        title
        copies
        borrow()
        return_copy()
    }

    class Member {
        member_id
        name
        borrowed
    }

    Library "1" --> "*" Book
    Library "1" --> "*" Member
```

类图不是代码，但可以指导代码结构。

## 时序图

时序图关注：对象之间按时间顺序发生的消息调用。

```mermaid
sequenceDiagram
    participant User as Member
    participant Library
    participant Book

    User->>Library: borrow_book(member_id, isbn)
    Library->>Book: borrow()
    Book-->>Library: success
    Library-->>User: borrow completed
```

时序图适合解释一个具体流程，例如借书、下单、支付、通知。

## 三种图的区别

| 图 | 关注点 | 典型问题 |
|---|---|---|
| 用例图 | 用户目标 | 谁使用系统？要完成什么？ |
| 类图 | 静态结构 | 有哪些类？类之间什么关系？ |
| 时序图 | 动态交互 | 这个流程中对象如何依次调用？ |
