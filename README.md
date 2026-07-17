# 🎉 Event Management System

A web-based Event Management System developed using **Python**, **Flask**, and **SQLite**. The application helps organizers manage events, registrations, participants, and event information through an easy-to-use web interface.

---

# 🚀 Project Overview

The Event Management System is designed to simplify event organization and participant management. It allows administrators to create events, manage registrations, and organize event-related information from a centralized dashboard.

---

# ✨ Features

## 🔐 User Authentication

- Secure Login System
- Administrator Access
- Session Management

---

## 🎉 Event Management

- Create Events
- Edit Event Details
- Delete Events
- View Upcoming Events

---

## 👥 Participant Management

- Register Participants
- View Participant Information
- Manage Registrations
- Search Records

---

## 📊 Dashboard

- Event Overview
- Participant Statistics
- Event Listings
- Simple Navigation

---

# 🏗️ System Architecture

```
                 User
                   │
                   ▼
          Flask Web Application
                   │
        ------------------------
        │                      │
 Authentication         Event Module
        │                      │
        └──────────────┬───────┘
                       ▼
                SQLite Database
```

---

# 🛠️ Tech Stack

## Backend

- Python
- Flask

## Frontend

- HTML5
- CSS3
- JavaScript
- Jinja2 Templates

## Database

- SQLite

## Tools

- Git
- GitHub
- VS Code

---

# 📂 Project Structure

```
Event-Management-System/

├── app.py
├── config.py
├── init_db.py
├── requirements.txt
├── static/
├── templates/
├── utils/
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/UsairamPasha/event-management-system.git
```

## Navigate to Project

```bash
cd event-management-system
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Initialize Database

```bash
python init_db.py
```

## Run Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 📸 Screenshots

## 🌐 Landing Page

![Landing Page](screenshots/landing page.png)

---

## 🏠 Home Page

![Home Page](screenshots/home.png)

---

## 🔑 Admin Login

![Admin Login](screenshots/admin login.png)

---

## 📊 Admin Dashboard

![Admin Dashboard](screenshots/admin dashboard.png)

---

## 👤 User Login

![User Login](screenshots/user login.png)

---

## 📝 User Registration

![User Registration](screenshots/register.png)

---

# 🔮 Future Improvements

- Email Notifications
- Online Ticket Booking
- QR Code Event Tickets
- Event Categories
- Payment Integration
- Analytics Dashboard

---

# 👨‍💻 Developer

**Muhammad Usairam Pasha**

BS Computer Science Student

Python Developer | Flask Developer | Django Developer | AI & Machine Learning Enthusiast

📍 Pakistan

📧 Shubanapasha@gmail.com
