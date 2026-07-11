# 🏟️ Sports Facility Booking System

A full-stack Sports Facility Booking Platform built using **FastAPI**, **PostgreSQL**, **SQLAlchemy**, **Jinja2**, **Bootstrap**, and **JWT Authentication**.

The system allows customers to browse sports facilities, make bookings with intelligent conflict detection, and manage their reservations, while administrators can efficiently manage sports, facilities, pricing rules, users, and bookings through a dedicated admin dashboard.

---

## 📸 Project Screenshots

### 🏠 Home Page

![Home Page](screenshots/home-page.png)


---

### 👤 Customer Dashboard

![Customer Dashboard](screenshots/customer-dashboard.png)

---

### 📅 My Bookings

![My Bookings](screenshots/my-bookings.png)

---



### 👨‍💼 Admin Dashboard

![Admin Dashboard](screenshots/admin-dashboard.png)

---

### ⚙️ Sports Management

![Manage Sports](screenshots/manage-sports.png)

---

### 🏢 Facilities Management

![Manage Facilities](screenshots/manage-facilities.png)

---


### 👥 User Management

![Users](screenshots/manage-users.png)



---

## ✨ Features

### 👤 Customer Features

- User Registration
- Secure Login using JWT Authentication
- Browse Sports
- Explore Available Facilities
- Book Sports Facilities
- View Personal Booking History
- Cancel Existing Bookings
- Responsive Customer Dashboard
- View User Profile

---

### 👨‍💼 Admin Features

- Admin Authentication
- Dashboard Overview
- Manage Sports
- Manage Facilities
- Manage Pricing Rules
- View & Manage All Bookings
- View All Registered Users
- Role-Based Authorization

---

### ⚡ Booking Features

- Intelligent Booking Conflict Detection
- Prevents Double Booking
- Availability Checking
- Dynamic Pricing Calculation
- Booking Validation
- Secure User-specific Booking Access

---

## 🔐 Security Features

- JWT Authentication
- Password Hashing using bcrypt
- Role-Based Access Control
- Protected API Endpoints
- User Authorization
- Secure Password Storage

---

## 🛠️ Tech Stack

### Backend

- FastAPI
- SQLAlchemy ORM
- PostgreSQL
- Pydantic
- JWT Authentication
- Passlib
- python-jose

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Jinja2 Templates

### Database

- PostgreSQL

### Development Tools

- Git
- GitHub
- Swagger UI
- Uvicorn

---

## 📂 Project Structure

```
sports-facility-booking/
│
├── app/
│   ├── routes/
│   ├── auth.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── auth/
│   ├── admin/
│   ├── dashboard/
│   ├── booking/
│   ├── sports/
│   ├── facilities/
│   └── base.html
│
├── screenshots/
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/sports-facility-booking.git

cd sports-facility-booking
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env`

```env
DATABASE_URL=postgresql://username:password@localhost:5432/sports_booking

SECRET_KEY=your_secret_key_here
```

---

### Run Application

```bash
uvicorn app.main:app --reload
```

Application

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## 🔑 Authentication

### Register

```
POST /auth/register
```

### Login

```
POST /auth/login
```

Returns

- JWT Access Token

Use

```
Authorization: Bearer <token>
```

for protected endpoints.

---

## 📚 Main API Endpoints

### Authentication

```
POST /auth/register

POST /auth/login

GET /auth/me
```

---

### Sports

```
GET /sports

POST /sports

PUT /sports/{id}

DELETE /sports/{id}
```

---

### Facilities

```
GET /facilities

POST /facilities

PUT /facilities/{id}

DELETE /facilities/{id}
```

---

### Pricing Rules

```
GET /pricing-rules

POST /pricing-rules

PUT /pricing-rules/{id}

DELETE /pricing-rules/{id}
```

---

### Bookings

```
POST /bookings

GET /bookings

DELETE /bookings/{id}

GET /bookings/availability/{facility_id}
```

---

## 🗄️ Database Tables

The project uses the following database tables:

- Users
- Sports
- Facilities
- Pricing Rules
- Bookings

Relationships are managed using SQLAlchemy ORM.

---

## ⭐ Highlights

- JWT Authentication
- Role-Based Authorization
- Customer Dashboard
- Admin Dashboard
- Booking Conflict Detection
- Dynamic Pricing Engine
- PostgreSQL Integration
- RESTful API Design
- Responsive UI
- Secure Password Hashing
- Full CRUD Operations

---

## 🚀 Future Improvements

- Online Payment Gateway
- Email Notifications
- Booking Calendar
- QR Code Check-in
- Facility Reviews & Ratings
- Booking Analytics
- Redis Caching
- Docker Deployment

---

## 📌 Live Demo

**Application**

Coming Soon

**API Documentation**

Coming Soon

---

## 👨‍💻 Author

### Challa Sreevarshini

GitHub

https://github.com/CSVarshini2967

LinkedIn

https://www.linkedin.com/in/challasreevarshini2967

---

