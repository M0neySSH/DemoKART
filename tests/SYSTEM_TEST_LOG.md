# System & Testing Log (Unit 4)

## 1. System Testing (End-to-End)
**Scenario**: User Registration to Purchase Flow.
-   **Step 1**: Register User "Alice".
    -   *Result*: Generated ID `ABC123`.
-   **Step 2**: Add Item (Admin).
    -   *Input*: Name="Laptop", Price=500, Qty=10.
    -   *Result*: Item ID `1` created.
-   **Step 3**: Buy Item.
    -   *Input*: User `ABC123` buys Item `1` (Qty 2).
    -   *Result*: Total=1000. Receipt generated. Stock reduced to 8.
    -   *Pass/Fail*: **PASS**

## 2. White Box Testing Analysis
**Focus**: `buy_items()` logic path.
-   **Path 1**: User ID invalid -> Returns Error.
-   **Path 2**: Item ID invalid -> Returns Error.
-   **Path 3**: Stock < Qty -> "Not enough stock".
-   **Path 4**: Stock >= Qty -> Success transaction.
*All paths covered in the logic.*

## 3. Debugging Log
-   **Issue**: Program crashed when User entered "abc" for Price.
-   **Fix**: Added `get_valid_input` wrapper with `try-except ValueError`.
-   **Verification**: Entered "abc", system prompted "Invalid Input".
