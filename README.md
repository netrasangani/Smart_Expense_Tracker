# 💰 Smart Expense Tracker

A modular expense tracking web application built using **Python**, **FastAPI**, **HTML**, **CSS**, and **JavaScript**. The application enables users to manage daily expenses, monitor their budget, and view expense reports through a simple web interface.

---

## 📌 Project Overview

The Smart Expense Tracker is designed to help users keep track of their expenses efficiently. The backend is developed using **FastAPI**, while the frontend is built with **HTML**, **CSS**, and **JavaScript**. Expense data is stored in a JSON file, making the application lightweight and easy to understand.

This project demonstrates:
- Modular Python project structure
- REST API development using FastAPI
- Frontend and backend integration
- JSON-based data storage
- Object-Oriented Programming (OOP)

---
## 🎥 Project Demo

A complete demonstration of the application is available here:

**Demo Video:**  
https://drive.google.com/file/d/1GDnvVTmlxUjEeaOSR_LFv0RelaQQ7ojV/view?usp=sharing

---

## ✨ Features

- ➕ Add Expense
- 👀 View All Expenses
- 🗑️ Delete Expense
- 💰 Budget Summary
- 📊 Expense Reports
- 🌐 REST APIs using FastAPI
- 💾 JSON Data Storage
- 🎨 HTML/CSS/JavaScript Frontend

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| FastAPI | REST API Framework |
| HTML | Frontend Structure |
| CSS | Styling |
| JavaScript | Frontend Logic |
| Jinja2 | HTML Templates |
| JSON | Data Storage |
| Uvicorn | ASGI Server |

---

## 📂 Project Structure

```text
Smart_Expense_Tracker/
│
├── app/
│   ├── api.py
│   ├── budget.py
│   ├── config.py
│   ├── database.py
│   ├── expense.py
│   ├── logger.py
│   ├── reports.py
│   ├── utils.py
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── data/
│   └── expenses.json
│
├── logs/
├── reports/
├── tests/
│
├── run.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/netrasangani/Smart_Expense_Tracker.git
```

### 2️⃣ Navigate to the Project Folder

```bash
cd Smart_Expense_Tracker
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the FastAPI Server

```bash
python -m uvicorn app.api:app --reload
```

### 5️⃣ Open the Application

Open your browser and visit:

```
http://127.0.0.1:8000
```

### 6️⃣ View API Documentation

FastAPI automatically generates interactive API documentation.

Open:

```
http://127.0.0.1:8000/docs
```

---

## 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Home Page |
| GET | `/expenses` | Get All Expenses |
| POST | `/expenses` | Add New Expense |
| DELETE | `/expenses/{expense_id}` | Delete Expense |
| GET | `/budget` | Budget Summary |
| GET | `/reports` | Expense Reports |

---

## 📈 Future Enhancements

- Update Expense
- Search & Filter Expenses
- User Authentication
- SQLite/MySQL Integration
- Monthly Analytics
- Expense Charts
- PDF Report Export

---

## ⭐ Acknowledgement

This project was developed to understand **Python project structure**, **FastAPI**, **REST API development**, and **frontend-backend integration** as part of an internship learning assignment.
