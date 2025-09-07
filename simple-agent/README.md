# 🚀 Simple UV Application

This is a minimal Python project bootstrapped using **[uv](https://github.com/astral-sh/uv)**.

---

## 📦 Project Structure
```
simple-app/
├── src/
│   └── simple_app/
│       └── __init__.py
│       └── main.py
├── pyproject.toml
└── README.md
```

---

## ⚙️ Prerequisites
- Python 3.9+
- [uv](https://github.com/astral-sh/uv) installed

---

## 🛠️ Setup Instructions

### 1️⃣ Initialize a new project (already done here)
```bash
uv init simple-app
```
![alt text](image.png)
---

### 2️⃣ Sync dependencies
```bash
uv sync
```
![alt text](image-1.png)
---

### 3️⃣ Run the app
```bash
uv run src/simple_app/main.py
```

or simply:

```bash
uv run main.py
```
![alt text](image-2.png)
---

## 📜 Code Example (`main.py`)

```python
def print_details():
    print_name()
    print_roll_number()

def print_name():
    print("Name: Hafiz Muhammad Hassaan Ilyas")

def print_roll_number():
    print("PIAIC Reg# PIAIC105360")

if __name__ == "__main__":
    print_details()
```

---

## ✅ Expected Output

```
Name: Hafiz Muhammad Hassaan Ilyas
PIAIC Reg# PIAIC105360
```

---

## 📄 License
This project is licensed under the MIT License.
