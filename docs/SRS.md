# Software Requirement Specification (SRS) - DemoKART

## 1. Introduction
DemoKART is a CLI-based E-commerce prototype designed to demonstrate software engineering principles such as **Rapid Application Development (RAD)** and **Functional Decomposition**.

### 1.1 Purpose
To provide a simple, text-based interface for Shop Owners (Admin) and Customers to exchange goods.

## 2. Modeling & Charts (Unit 2)

### 2.1 Data Flow Diagram (DFD)
```mermaid
graph TD
    User([User]) -- Input --> Interface[CLI Interface]
    Interface -- "CRUD" --> Controller[Functions (register/buy)]
    Controller -- SQL --> DB[(SQLite Database)]
    DB -- Data --> Controller
    Controller -- Display --> Interface
```

### 2.2 UML Class Diagram (Conceptual)
```mermaid
classDiagram
    class User {
        +Integer id
        +String unique_id
        +register()
        +buy_items()
    }
    class ShopItem {
        +String name
        +Float price
        +update_price()
    }
    class Receipt {
        +generate_qr()
        +save_to_db()
    }
    User "1" --> "*" Receipt : Generates
    User "1" --> "*" ShopItem : Buys
```

## 3. Functional Requirements
1.  **Authentication**: Users must register and receive a Unique ID.
2.  **Inventory Management**: Admins can Add, Update, and Delete items.
3.  **Transaction Processing**: System must calculate totals, deduct stock, and generate a receipt (with QR code).

## 4. Non-Functional Requirements
-   **Security**: Minimal (No password, unique ID only).
-   **Performance**: Immediate response (<100ms) for local DB operations.
-   **Integrity**: ACID properties maintained via SQLite transactions.
