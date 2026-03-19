# 🚀 FastAPI Inventory System

A full-stack inventory management application built with **FastAPI**, **SQLAlchemy**, **MySQL**, and a simple **React UI** for managing products.

---

## 📌 Features

- Product CRUD (Create, Read, Update, Delete)
- FastAPI RESTful API
- MySQL database integration
- SQLAlchemy ORM (modern 2.0 style)
- Simple UI (React)
- Swagger API Docs (/docs)

---

## 🛠️ Tech Stack

### Backend
- FastAPI
- SQLAlchemy
- MySQL
- PyMySQL

### Frontend
- React (Create React App)

---

## ⚙️ Setup Guide

### 1. Clone Repository

git clone https://github.com/yourusername/fastapi-inventory-system.git
cd fastapi-inventory-system

---

### 2. Frontend Setup

cd frontend
npm install
npm start

Runs on: http://localhost:3000

---

### 3. Backend Setup

cd ../
python -m venv .venv

Activate virtual environment:

Windows (PowerShell):
.venv\Scripts\Activate.ps1

Windows (CMD):
.venv\Scripts\activate.bat

Linux / macOS:
source .venv/bin/activate

---

Install dependencies:

pip install -r requirements.txt

If still no requirements.txt:

pip freeze > requirements.txt

---

Run FastAPI server:

uvicorn main:app --reload

API: http://localhost:8000
Docs: http://localhost:8000/docs

---

## 🛢️ Database Setup (MySQL)

CREATE DATABASE fastapi_db;

CREATE USER 'fastapi'@'localhost' IDENTIFIED BY 'fastapi123';

GRANT ALL PRIVILEGES ON fastapi_db.* TO 'fastapi'@'localhost';

FLUSH PRIVILEGES;

---

## 🔗 Database Connection

mysql+pymysql://fastapi:admin@localhost:3306/fastapi_db

---

## 📁 Project Structure

fastapi-inventory-system/
│
├── main.py
├── models.py
├── database_schema.py
├── config.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── .gitignore
├── README.md
└── requirements.txt

---

## 🧠 Notes

- Use .env for sensitive configs
- .venv, node_modules, __pycache__ are ignored via .gitignore
- Uses modern SQLAlchemy (Mapped, mapped_column)

---

## 🚀 Future Improvements

- Authentication (JWT)
- Search & filtering
- UI improvements
- Unit tests
- Deployment (Render / Railway / Vercel)

---

## 👨‍💻 Author

Bryan Lontoc
Software Engineer | Backend Developer