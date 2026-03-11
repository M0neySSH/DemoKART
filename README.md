<div align="center">
  <img src="demo.svg" alt="DemoKART Terminal Demo" width="700">

  <h1>🛒 DemoKART CLI</h1>
  <p><strong>A beautifully crafted, feature-rich Shopping Cart built purely in Python.</strong></p>

  <p>
    <a href="https://www.python.org/downloads/release/python-380/"><img src="https://img.shields.io/badge/python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+"></a>
    <a href="https://github.com/M0neySSH/DemoKART/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="License: MIT"></a>
    <a href="https://github.com/Textualize/rich"><img src="https://img.shields.io/badge/UI-Rich-magenta.svg?style=for-the-badge&logo=terminal&logoColor=white" alt="UI: Rich"></a>
    <a href="https://www.sqlite.org/index.html"><img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="DB: SQLite"></a>
  </p>

  <p>
    <a href="#-features">Features</a> •
    <a href="#%EF%B8%8F-installation">Installation</a> •
    <a href="#-usage">Usage</a> •
    <a href="#-contributing">Contributing</a>
  </p>
</div>

---

## ⚡ Introduction

**DemoKART** takes the standard command-line shopping cart project and elevates it to a stunning visual experience. Utilizing the **Rich** text library to generate beautiful console panels, tables, and colors, it turns a simple terminal into a premium backend interface.

Data is managed securely and persistently using **SQLite**, while unique transaction receipts are generated dynamically into scannable **QR Codes**.

---

## ✨ Features

<table>
  <tr>
    <td width="50%">
      <h3>👤 User Architecture</h3>
      <ul>
        <li><b>Secure Registration</b> with Email & Regex Phone Validation</li>
        <li><b>Unique ID Engine:</b> Auto-generates 6-character IDs</li>
        <li><b>Paginated Database:</b> Beautiful multi-page user viewer</li>
      </ul>
    </td>
    <td width="50%">
      <h3>🛍️ Inventory Management</h3>
      <ul>
        <li><b>Add / Update</b> Float-Pricing & Integer Quantity</li>
        <li><b>Live Stock Sync</b></li>
        <li><b>Paginated Catalog</b></li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>💳 Cart & Checkout</h3>
      <ul>
        <li><b>Live Auto-Calculator:</b> Deduplicates logic from cart lists</li>
        <li><b>Defensive Input:</b> Blocks over-budget/out-of-stock items</li>
      </ul>
    </td>
    <td width="50%">
      <h3>🧾 Digital Receipts & Analytics</h3>
      <ul>
        <li><b>QR Generation:</b> Outputs scannable <code>.png</code> receipts</li>
        <li><b>Analytics:</b> Persistent Sales Tracking</li>
      </ul>
    </td>
  </tr>
</table>

### 🔎 Want to learn more?
Check out our detailed [**FEATURES.md**](FEATURES.md) file for a deep dive into the system!

---

## ⚙️ Installation

DemoKART requires virtually no setup beyond its `pip` dependencies.

```bash
# 1. Clone the repository
git clone https://github.com/M0neySSH/DemoKART.git

# 2. Enter the directory
cd DemoKART

# 3. Install required packages
pip install rich pyqrcode pypng
```

---

## 💻 Usage

Running DemoKART is as simple as launching the script. The SQLite database (`data.db`) will auto-generate if it does not already exist!

```bash
python main.py
```

### 🎮 The Workflow:
1. Hit `1` to **Register** a new user. Keep note of the generated 6-digit ID!
2. Hit `4` to **Fill the Shop** with stock.
3. Hit `8` to **Buy Items**. Enter your ID, checkout, and experience the generated QR receipt!

---

## 🛡️ Exception Handling & Stability

Built with **Defensive Programming**, the application guarantees it will never crash due to bad user input during runtime. Prompt inputs are strictly cast to their required paradigms, continuously validating strings, integers, and floats without terminating the program.

---

## 🤝 Contributing & License

Contributions, issues, and feature requests are heartily welcome! <br/>
Take a look at the [**CONTRIBUTING.md**](CONTRIBUTING.md) guide and the [**CHANGELOG.md**](CHANGELOG.md) to see where the project is heading.

<br>

<div align="center">

This project is [**MIT**](https://github.com/M0neySSH/DemoKART/blob/main/LICENSE) licensed.<br/>
Developed with ❤️ by [**Manish**](https://github.com/M0neySSH)

</div>
