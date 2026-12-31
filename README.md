# ⚔️ Adventure Vault

**Your RPG Command Center**

Adventure Vault is a Python-based command-line RPG management system. It allows users to create and manage heroes, assign quests, manage inventories, search and sort records, and view adventure statistics.

## ✨ Features

### 🦸 Hero Management
- Create new heroes.
- View all heroes.
- Delete heroes.
- Manage hero attributes such as health, attack, defense, level, XP and gold.

### 📜 Quest Management
- Create quests with different difficulty levels.
- Assign quests to heroes.
- Complete quests and earn rewards.
- Track pending and completed quests.
- View quest information.

### 🎒 Inventory Management
- Add weapons, armor and consumable items.
- Update item quantities.
- Delete inventory items.
- Assign items to heroes.

### 🔍 Searching Algorithms
- Linear Search for hero and quest information.
- Binary Search for hero IDs and quest IDs.

### 📊 Sorting Algorithms
- Bubble Sort.
- Selection Sort.
- Insertion Sort.
- Sort heroes and quests using different attributes.

### 📈 Statistics
- Total heroes and quests.
- Completed and pending quests.
- Total inventory items.
- Highest XP hero.
- Total gold owned by heroes.
- Most popular hero class.

### 💾 Data Storage
- JSON-based data storage.
- Save and load heroes, quests and inventory records.

## 🛠️ Technologies Used

- Python
- JSON
- Pandas
- Colorama
- Tabulate
- Git and GitHub

## 📁 Project Structure

```text
Adventure_Vault/
│
├── algorithms/
│   ├── searching.py
│   └── sorting.py
│
├── data/
│   ├── heroes.json
│   ├── quests.json
│   └── inventory.json
│
├── managers/
│   ├── hero_managers.py
│   ├── quest_managers.py
│   └── inventory_manager.py
│
├── utilities/
│   ├── file_handler.py
│   ├── statistics.py
│   └── validators.py
│
├── .gitignore
├── __init__.py
├── main.py
├── README.md
└── requirements.txt
```

## 🚀 Installation and Setup

### 1. Clone the repository

The project uses `Adventure_Vault` as its Python package name, so clone it into a folder with that exact name:

```bash
git clone https://github.com/luckyraha86-jpg/Adventure-Vault.git Adventure_Vault
```

### 2. Create a virtual environment

Run these commands from the directory containing the `Adventure_Vault` folder:

```bash
python -m venv Adventure_Vault/.venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\Adventure_Vault\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
Adventure_Vault\.venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
python -m pip install -r Adventure_Vault/requirements.txt
```

### 5. Run the application

Run this command from the directory containing the `Adventure_Vault` folder:

```bash
python -m Adventure_Vault.main
```

## 🎮 About the Project

Adventure Vault was developed as a practical Python learning project to apply concepts such as object-oriented programming, algorithms, data structures, file handling, modules, packages, input validation and Git version control.

---

**Developed with Python 🐍**