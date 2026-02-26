# Sports Facility Booking System

A comprehensive RESTful API for managing sports facility bookings with intelligent conflict detection, dynamic pricing, and role-based access control.

![API Overview](screenshots/api-overview.png)

## 🎯 Features

### User Management
- User registration and authentication with JWT tokens
- Role-based access control (Admin/Customer)
- Secure password hashing with bcrypt

### Sports & Facilities Management
- CRUD operations for sports and facilities
- Filter facilities by sport type
- Active/inactive facility management

### Dynamic Pricing System
- Configurable pricing rules based on:
  - Day type (Weekday/Weekend)
  - Time type (Peak/Off-peak)
  - Sport type
- Automatic price calculation at booking time

### Intelligent Booking System
- **Conflict Detection**: Prevents double-booking of facilities
- **Availability Checking**: View available time slots
- **Booking Management**: Create, view, and cancel bookings
- **User Privacy**: Users can only view/modify their own bookings
- **Admin Oversight**: Admins can view and manage all bookings

## 🛠️ Technologies Used

- **Backend Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens)
- **Password Hashing**: bcrypt via Passlib
- **API Documentation**: Swagger UI (built-in FastAPI)

## 📋 Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/sports-facility-booking.git
cd sports-facility-booking
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Database

Create a PostgreSQL database:
```sql
CREATE DATABASE sports_booking;
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:
```env
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/sports_booking
SECRET_KEY=your-secret-key-here
```

**Important**: Replace `yourpassword` with your PostgreSQL password. Use `%40` instead of `@` if your password contains `@`.

### 6. Run the Application
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## 📚 API Documentation

Once the server is running, visit:
- **Interactive API Docs**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc

## 🔐 Authentication

### Register a New User
```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe",
  "phone_number": "1234567890",
  "role": "customer"
}
```

### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

Response includes JWT token for authenticated requests.

## 📖 Usage Examples

### Create a Sport (Admin Only)
```http
POST /sports
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Tennis",
  "description": "Professional tennis courts"
}
```

### Create a Facility (Admin Only)
```http
POST /facilities
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Tennis Court 1",
  "sport_id": 1,
  "capacity": 4,
  "description": "Outdoor clay court",
  "is_active": true
}
```

### Create a Booking
```http
POST /bookings
Authorization: Bearer <token>
Content-Type: application/json

{
  "facility_id": 1,
  "booking_date": "2025-03-01",
  "start_time": "09:00:00",
  "end_time": "11:00:00",
  "number_of_players": 2,
  "notes": "Morning session"
}
```

![Booking Creation](screenshots/create-booking-response.png)

### Check Availability
```http
GET /bookings/availability/1?booking_date=2025-03-01
```

## 🗄️ Database Schema

The system uses 5 main tables:

- **users**: User accounts and authentication
- **sports**: Types of sports offered
- **facilities**: Physical facilities (courts, fields, etc.)
- **pricing_rules**: Dynamic pricing configuration
- **bookings**: Facility reservations

![Database Schema](screenshots/database-schema.png)

## 🔒 Security Features

- Password hashing with bcrypt
- JWT token-based authentication
- Role-based access control
- Protected endpoints requiring authentication
- User data isolation (users can only access their own bookings)

## ✨ Key Highlights

### Conflict Detection

The system prevents double-booking by checking for time overlaps:

![Conflict Detection](screenshots/conflict-detection.png)

### Dynamic Pricing

Prices are automatically calculated based on:
- Duration of booking
- Day of week (weekday/weekend)
- Time of day (peak/off-peak)
- Sport type

Example:
- Weekday off-peak: $30/hour
- Weekday peak: $50/hour
- Weekend: $70/hour

## 📁 Project Structure
```
appointment-booking/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── database.py          # Database connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication utilities
│   └── routes/
│       ├── __init__.py
│       ├── auth.py          # Authentication endpoints
│       ├── sports.py        # Sports CRUD
│       ├── facilities.py    # Facilities CRUD
│       ├── pricing_rules.py # Pricing CRUD
│       └── bookings.py      # Booking management
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🧪 Testing

1. Start the server: `uvicorn app.main:app --reload`
2. Visit: http://127.0.0.1:8000/docs
3. Use the interactive API documentation to test endpoints

### Test Scenarios

1. **Register** as admin and regular user
2. **Create** sports, facilities, and pricing rules as admin
3. **Book** facilities as regular user
4. **Test conflict detection** by booking overlapping times
5. **Verify pricing** for different days/times
6. **Check availability** for specific dates


## 👤 Author

Your Name
- GitHub: [@CSVarshini2967](https://github.com/CSVarshini2967)
- LinkedIn: [challasreevarshini2967](https://www.linkedin.com/in/challasreevarshini2967)



**Note**: This is a portfolio project demonstrating backend development skills including REST API design, database management, authentication, and business logic implementation.
```

---
