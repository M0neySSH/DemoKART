# 🌟 Features of DemoKART

DemoKART is heavily loaded with an array of functionalities aimed at creating an expansive interactive terminal-based experience. Below is a detailed feature-by-feature breakdown of the system capabilities.

---

## 👥 Integrated User Ecosystem
*   **Secure Registration**: DemoKART implements robust defensive programming by catching and validating data constraints at input time (e.g. Valid emails require `@` tags, and phone numbers require 10-digits strictly).
*   **Unique Traceable IDs**: No names or usernames are required to login; security operates off an automatically generated 6-character, unique alphanumeric ID given post-registration.
*   **Tabular Pagination View**: Viewing a massive dataset of users is optimized via multi-page support. Only 5 users are loaded simultaneously per page, ensuring no console cluttering.

## 🛒 Inventory Mechanics
*   **Add & Manage**: Administrators can freely inject new inventory into the shop with floating-point prices and integer quantities.
*   **Live Updates**: Changed an item's tag or price? It can be dynamically modified within the main interface instantly updating across all current client sessions.
*   **Stock Control**: Automatically prevents end-users from adding more items to their carts than exist locally in the `PyShop` warehouse. Automatically subtracts from available warehouse counts upon successful transaction.

## 🧾 Billing and Analytics
*   **Checkout & Deductions**: The billing process creates an exact representation of every item multiplied directly by its ordered quantity, factoring an exact total receipt value.
*   **Rich Receipts**: Receipts are populated inside a modern, beautifully rounded-edge CLI panel via `Textualize Rich`, making console text feel like a premium front-end UI.
*   **QR Encoding**: Every final transaction creates a unique `.png` QR Code containing your personalized receipt using `pyqrcode`—which can be scanned immediately via any standard smartphone camera!
*   **Sales History Storage**: All transactions are successfully cached via SQLite allowing shop operators to retrospectively browse the `Sales History` tab detailing buyer IDs, timestamps, and receipt totals.

## 🛡️ Robust Architecture
*   **Defensive Exception Handling**: All I/O operations implement `Try/Except` blocks explicitly. If an unexpected string is injected over an INT prompt, the application catches the runtime error rather than terminating—keeping sessions stable forever.
*   **Persistency**: All data relies on an auto-injected `data.db` SQLite engine file ensuring you can always resume operations entirely independent of runtime lifecycles.

---
*Developed by Manish | [GitHub Profile](https://github.com/M0neySSH)*
