# 🔐 Password Strength Analyzer

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)
![Security](https://img.shields.io/badge/Security-Bcrypt-green)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 📌 Overview

This project is designed for educational purposes and demonstrates secure password handling techniques used in real-world applications.

A Python-based **Password Strength Analyzer** that evaluates password security using complexity rules, regex validation, and secure storage with bcrypt hashing and SQLite database integration.

---

## 🚀 Features

- 🔍 Password strength analysis (Weak / Medium / Strong)
- 🔑 Checks length, uppercase, lowercase, numbers, symbols
- 🚫 Detects common and weak passwords
- 🔄 Generates strong random passwords
- 🧠 Prevents password reuse using database
- 🔐 Secure hashing with bcrypt
- 💾 SQLite database storage

---

## 🛠️ Technologies Used

- 🐍 Python 3
- 🗄️ SQLite
- 🔐 bcrypt
- 🔎 Regex

---

## 📁 Project Structure

```text
password_strength_analyzer/
│
├── main.py
├── analyzer.py
├── generator.py
├── database.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Step 1: Install dependencies

```bash
pip install bcrypt
```

---

## ▶️ Run Project

```bash
python main.py
```

---

## 📌 Example Output

```
===== PASSWORD STRENGTH ANALYZER =====
1. Analyze Password
2. Generate Strong Password
3. Exit
```

---

## 🧠 Concepts Learned

This project helps understand:

- Password security fundamentals
- Hashing using bcrypt
- Database integration using SQLite
- Regex validation techniques
- Prevention of password reuse
- Secure software design principles
- Basic cybersecurity concepts

---

## 🔐 Security Concepts Applied

- Password hashing (bcrypt)
- No plain-text password storage
- Password reuse detection
- Input validation using regex

---

## 🚀 Future Improvements

- 🌐 Web version using Flask
- 🖥️ GUI version using Tkinter
- 📊 Password strength meter visualization
- 🔐 Advanced encryption techniques
- 📱 Mobile-friendly version

---

## 👩‍💻 Author

Khushi

---

## 📌 Note

This project is part of my Python learning journey focused on cybersecurity and secure coding practices.

---

## ⭐ Project Goal

To learn and demonstrate **password security, hashing, and database integration** using Python in a real-world style project.