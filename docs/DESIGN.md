# Software Design Document (SDD) - DemoKART

## 1. Architecture (Unit 3)
DemoKART uses a **2-Tier Client-Server Architecture** (embedded).
-   **Tier 1: Presentation & Logic Layer**: `main.py` handles input/output and business logic.
-   **Tier 2: Data Layer**: `data.db` (SQLite) handles persistence.

## 2. Design Methodology
We utilize the **Functional Programming Paradigm**, decomposing the problem into small, reusable functions:
-   `register_user()`: Handles user onboarding.
-   `buy_items()`: Handles complex transaction logic.

### 2.1 Structured Design - Coupling & Cohesion
-   **Cohesion**:
    -   *High Cohesion*: `create_required_tables` relates ONLY to DB setup.
    -   *High Cohesion*: `get_valid_input` handles ONLY input validation.
-   **Coupling**:
    -   *Low Coupling*: Business logic uses `sqlite3` driver abstraction, not raw file I/O.

## 3. SDLC Model: RAD (Rapid Application Development)
**Why RAD?**
-   **Prototyping**: We built `main.py` quickly to test the "Shopping" concept.
-   **Evolutionary**: Features (QR Code, Validation) were added in subsequent iterations.
-   **User Feedback**: Immediate testing via CLI allowed for quick fixes (e.g., adding `try-except` blocks).
