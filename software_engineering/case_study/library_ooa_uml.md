# 图书馆系统 OOA 与 UML

## OOA 分析

### 参与者

| 参与者 | 目标 |
|---|---|
| Member | 借书、还书。 |
| Librarian | 添加图书、注册会员。 |

### 用例

| 用例 | 描述 |
|---|---|
| Borrow Book | 会员借出有库存的书。 |
| Return Book | 会员归还已借图书。 |
| Add Book | 管理员添加图书库存。 |
| Register Member | 管理员注册新会员。 |

### 领域对象

| 对象 | 职责 |
|---|---|
| `Library` | 管理图书和会员，协调业务流程。 |
| `Book` | 保存图书信息和库存，处理借出归还。 |
| `Member` | 保存会员信息和已借图书。 |

## 用例图

```mermaid
flowchart LR
    Member[Member]
    Librarian[Librarian]

    Borrow((Borrow Book))
    Return((Return Book))
    AddBook((Add Book))
    Register((Register Member))

    Member --> Borrow
    Member --> Return
    Librarian --> AddBook
    Librarian --> Register
```

## 类图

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

## 借书时序图

```mermaid
sequenceDiagram
    participant Member
    participant Library
    participant Book

    Member->>Library: borrow_book(member_id, isbn)
    Library->>Book: borrow()
    Book-->>Library: copies decreased
    Library-->>Member: borrowed list updated
```

## 分析结论

图书馆系统适合作为 OOP 练习，因为它有清楚的对象、状态、业务规则和对象协作流程。
