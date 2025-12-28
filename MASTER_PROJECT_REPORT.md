# MASTER PROJECT REPORT: DemoKART Software Engineering Analysis

**Project Name**: DemoKART  
**Developer**: Maneesh Bisht  
**Paradigm**: Functional Programming  
**SDLC Model**: RAD (Rapid Application Development)

---

## Features

- Easy to use
- Open source
- Cross platform
- Database for storing data
- Unique ID for each user
- Simulates the experience of shopping cart
- Add/View/Update/Delete users and products
- Generates a receipt for each transaction
- QR code for later retrieval of receipt on any device

---

## TABLE OF CONTENTS
1.  [Unit 1: Introduction to Software Engineering](#unit-1-introduction-to-software-engineering)
2.  [Unit 2: Software Requirement Analysis](#unit-2-software-requirement-analysis)
3.  [Unit 3: Design and Implementation](#unit-3-design-and-implementation)
4.  [Unit 4: Testing](#unit-4-testing)
5.  [Unit 5: Software Reliability & Verification](#unit-5-software-reliability--verification)

---

## Unit 1: Introduction to Software Engineering

### 1.1 Software Characteristics
DemoKART is a **System Software Prototype** designed to simulate an E-commerce transaction flow.
-   **Type**: Command Line Interface (CLI) Application.
-   **Evolution**: Evolved from a simple script to a database-backed application (Evolutionary Prototype).
-   **Paradigm**: **Functional Programming Paradigm** is used. The software is constructed by composing pure functions (`register_user`, `buy_items`) avoiding shared state where possible.

### 1.2 SDLC Model: RAD (Rapid Application Development)
We utilized the **RAD Model** for this project.
-   **Justification**: The requirements were "fuzzy" initially. We built a quick prototype (`main.py`) and iterated based on testing feedback.
-   **Process**:
    1.  **Planning**: defined basic "Shop" features.
    2.  **User Design**: CLI inputs were mocked up.
    3.  **Construction**: Rapid coding in Python using `sqlite3`.
    4.  **Cutover**: Final testing and packaging.

### 1.3 Software Crisis & Myths
-   **Myth**: "A working program is sufficient."
-   **Reality**: Without the documentation (this report) and testing (Unit 4), the program is essentially unmaintainable. DemoKART avoids the "Software Crisis" by implementing rigorous **Maintenance Documentation** (Unit 5).

### 1.4 Measures, Metrics & Indicators
We implemented **Automated Static Analysis** to measure the **Cyclomatic Complexity** of the source code.
-   **Tool**: Custom Python Script (`tools/analyze_complexity.py`).
-   **Results**:
    -   Average Complexity: **~5.6** (Highly Maintainable).
    -   Highest Complexity: `buy_items()` with score **15** (Candidate for Refactoring).
    -   *See full report in `docs/METRICS.md`*.

---

## Unit 2: Software Requirement Analysis

### 2.1 Functional Requirements
1.  **User Registration**: System must accept Name, Email, Phone, and Address to generate a Unique ID.
2.  **Product Management**: Admin must be able to Add/Delete items.
3.  **Shopping**: User must be able to add items to a cart and check out.
4.  **Receipt Generation**: System must generate a distinct receipt with a QR code.

### 2.2 Data Flow Diagram (DFD)
**Level 0 DFD**:
```mermaid
graph LR
    User[User/Admin] -- Inputs --> Process((DemoKART System))
    Process -- Data --> DB[(SQLite DB)]
    Process -- Receipt/Logs --> User
```

### 2.3 UML Class Diagram (Conceptual)
Although implemented functionally, the entities map as follows:
```mermaid
classDiagram
    class User {
        +String unique_id
        +register()
    }
    class Shop {
        +add_item()
        +buy_item()
        +update_stock()
    }
    User ..> Shop : Interacts
```

---

## Unit 3: Design and Implementation

### 3.1 Architecture
**2-Tier Architecture**:
-   **Client**: Python Script (`main.py`) containing Logic and UI.
-   **Server/Database**: SQLite File (`data.db`).

### 3.2 Structured Design: Coupling & Cohesion
-   **High Cohesion**: 
    -   `auth` logic is separate from `shopping` logic (conceptually).
    -   `get_valid_input()` is a highly cohesive utility function.
-   **Low Coupling**: 
    -   The Application logic does not know *how* `sqlite3` stores data, only that it executes SQL queries.

### 3.3 Design Verification
-   **Traceability**: Every function in `main.py` maps to a requirement in Unit 2.
-   **Control Coding**: Strict type checking was implemented in `get_valid_input` to monitor user data flow.

---

## Unit 4: Testing

### 4.1 Testing Strategies
-   **Unit Testing**: Isolated testing of `generate_unique_id()` to ensure unique, 6-char strings.
-   **Integration Testing**: Verification that `create_required_tables()` correctly initializes the database schema.
-   **System Testing**: End-to-End manual testing of the `Register -> Add Item -> Buy Item` flow.

### 4.2 White Box vs Black Box
-   **Black Box**: Tested inputting "10" for quantity. Expected: Success. Result: Success.
-   **White Box**: analyzed the `if quantity < qty:` branch in `buy_items()` to ensure the "Out of Stock" message triggers correctly.

### 4.3 Debugging
-   **Scenario**: Program crashed on float inputs.
-   **Fix**: Implemented `try-except ValueError` blocks.

---

## Unit 5: Software Reliability & Verification

### 5.1 Reliability & Exception Handling
**Defensive Programming** was adopted as a core principle.
-   **Fault Avoidance**: Input validation prevents "Garbage In".
-   **Fault Tolerance**: `try-except` blocks around Database commits ensure the data file doesn't get corrupted if a write fails.

### 5.2 Cost Estimation (COCOMO)
Using **Basic COCOMO** (Organic Mode):
-   **KLOC**: 0.43
-   **Effort**: ~1.0 Person-Month (Theoretical).
-   **Actual Effort**: ~6 Developer Hours.

### 5.3 Maintenance
-   **Reverse Engineering**: We created UML diagrams *after* code construction.
-   **Configuration Management**: Using Git for version control.
-   **Risk Analysis**:
    -   *Risk*: Data Loss. *Mitigation*: SQLite file is local and easily backed up.
    -   *Risk*: Scaling. *Mitigation*: Code is modular; DB can be swapped for PostgreSQL easily.
