# 📜 Changelog

All notable changes to the **DemoKART** project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - Initial Release

### ✨ Added
*   **User Management System:**
    *   Interactive user registration with validations (Email, Phone).
    *   Unique 6-character ID generation for each newly registered user.
    *   A tabular view to list all existing users (Pagination supported).
    *   Functionality to securely delete users using their unique ID.
*   **Shop Inventory Manager:**
    *   Interface to seamlessly add new items to the shop matrix (Item Name, Price, Quantity).
    *   Ability to remove existing items from the shop via designated numeric IDs.
    *   Ability to dynamically update item pricing and stock availability.
    *   Paginated, comprehensive table view for browsing the entire available catalog.
*   **Interactive Cart & Transactions:**
    *   Real-time purchasing workflow linked automatically with registered unique IDs.
    *   Robust stock verification (prevents over-purchasing or buying unavailable items).
    *   Auto-calculation system for total receipt pricing.
*   **Receipts and Insights:**
    *   Digital receipt generation rendered beautifully inside the CLI using the `Rich` module.
    *   Auto-generated localized QR codes storing the receipt strings via `pyqrcode`.
    *   Persistent SQLite analytics logging overall historical shop sales.
*   **Aesthetic Improvements:**
    *   Complete Terminal overhaul to utilize rich text formatting and panels via the `Rich` package.
*   **Documentation:**
    *   Initial documentation including `README.md`, `CONTRIBUTING.md`, and `FEATURES.md`.

---
*Developed by Manish | [GitHub Profile](https://github.com/M0neySSH)*
