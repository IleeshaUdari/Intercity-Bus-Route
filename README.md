# 🚌 Intercity Bus Route — Transit & Route Management System

## Layered FastAPI Backend Architecture for Intercity Bus Routes, Schedules & Bookings

A structured Intercity Bus Route management system built with Python and FastAPI that streamlines bus route configuration, stop management, timetable scheduling, and passenger bookings using a clean layered architecture (`routers.py`, `services.py`, `repository.py`, `moduels.py`, `database.py`).

The system combines:

- Modular REST API backend developed using Python and FastAPI (`routers.py`)
- Clean Layered Architecture separating HTTP routing, transit business rules, data access, and database persistence (`services.py`, `repository.py`, `moduels.py`, `database.py`)
- Structured schema validation & interactive OpenAPI/Swagger documentation

---

# 📌 Project Overview

Managing intercity bus networks and passenger schedules manually often leads to operational issues due to:

- Disconnected route definitions, intermediate bus stops, and departure timetables
- Double-booking of seats or overlapping vehicle schedules across routes
- Tightly coupled backend code where database queries mix directly with API routes
- Difficulty scaling route searches by origin, destination, and travel date

This system organizes intercity transit operations into a clean, maintainable FastAPI backend with strict separation of concerns.

The transit management workflows are powered by:

- FastAPI REST API route controllers (`routers.py`)
- Core transit & scheduling business logic (`services.py`)
- Data access & persistence repository layer (`repository.py` & `database.py`)
- Domain data models & validation schemas (`moduels.py`)

---

# 🎯 Project Objectives

The objectives of this system are:

- Digitize intercity bus route management, stop sequences, and departure schedules
- Implement a clean Layered Architecture (`Routers` $\rightarrow$ `Services` $\rightarrow$ `Repository` $\rightarrow$ `Database`)
- Enable fast origin-to-destination route lookup and seat availability checks
- Prevent schedule conflicts and invalid booking payloads through schema validation
- Deliver a reliable, well-documented REST API with interactive Swagger UI

---

# 🧠 System & Backend Architecture

## Layered Architecture Pattern

### FastAPI + Repository & Service Layer Separation

The system uses a structured `routers` / `services` / `repository` / `moduels` / `database` architecture because:

- Isolates HTTP request/response handling (`routers.py`) from transit business rules (`services.py`)
- Abstracts database connection and CRUD operations cleanly inside `repository.py` and `database.py`
- Enforces strict data validation and domain modeling via `moduels.py`
- Simplifies unit testing, feature expansion, and database scaling

---

# 🔍 Core Transit Modules & Features

The platform manages intercity bus operations across dedicated backend modules.

## Route & Stop Management

Includes:

- Intercity route creation (Origin, Destination, Distance, Estimated Duration)
- Intermediate boarding and drop-off stop sequencing
- Bus fleet & operator assignment per route
- Origin-to-destination route search and filtering

---

## Schedule & Timetable Coordination

Bus departures and arrivals are structured for clarity and accuracy:

- Daily and recurring departure/arrival timetables
- Seat capacity tracking and fare calculation per route segment
- Schedule status monitoring (Scheduled, Active, Completed, Cancelled)

---

## Data Validation & Persistence (`repository.py` & `database.py`)

The backend maintains reliable transit records by:

- Validating incoming route, schedule, and booking requests via `moduels.py`
- Centralizing database queries and transactions inside `repository.py` and `database.py`
- Returning clear HTTP status codes and error messages for invalid routes or unavailable seats

---

# 🏗 System Architecture

```text
Passenger / Admin Client
 ↓
FastAPI API Routers (routers.py)
 ↓
Transit Business Logic Layer (services.py)
 ↓
Data Access & Repository Layer (repository.py)
 ↓
Database Engine & Domain Models (database.py & moduels.py)
 ↓
Validated Intercity Routes, Schedules & Bookings
```

---

# 🖥 API & Interactive Documentation

The backend exposes interactive API documentation out of the box via FastAPI:

## Swagger UI & ReDoc

Users and developers can explore and test every transit endpoint directly in the browser:

- Interactive Swagger UI at `/docs`
- Structured ReDoc documentation at `/redoc`
- Full CRUD endpoints for Bus Routes, Schedules, and Bookings

---

# ✨ System Features

## Core Transit Endpoints

The system supports:

- Intercity bus route registration & lookup
- Origin-to-destination route filtering
- Timetable & departure schedule management
- Seat availability & passenger reservation endpoints

---

## Request Processing Flow

The application:

1. Receives HTTP request in FastAPI (`routers.py`)
2. Validates payload fields against domain models (`moduels.py`)
3. Executes route, fare, and scheduling rules (`services.py`)
4. Queries or updates records via `repository.py` and `database.py`
5. Returns structured JSON responses to the client

---

## Output

The application delivers:

- Validated JSON records for routes, stops, and schedules
- Clear confirmation and error-handling responses
- Interactive OpenAPI schema documentation

---

# 🛠 Technology Stack

## Programming

- Python

## Backend & API

- FastAPI (`routers.py`)
- Uvicorn
- Pydantic / Domain Models (`moduels.py`)

## Architecture & Database

- Layered Architecture (`routers.py`, `services.py`, `repository.py`)
- Database Layer (`database.py`)

## Development Tools

- Visual Studio Code
- Git

---

# 📂 Project Structure

```text
Intercity-Bus-Route/
│
├── database.py
│     Database connection, session management & table initialization
│
├── moduels.py
│     Domain data models & Pydantic request/response schemas
│
├── repository.py
│     Data access & persistence layer (CRUD database queries)
│
├── routers.py
│     FastAPI REST API route controllers & entry endpoints
│
├── services.py
│     Core transit business logic, route search & scheduling rules
│
├── requirements.txt
│     Project dependencies
│
├── .gitignore
│     Git ignore rules
│
└── README.md
```

---

# ⚙ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Run Application

## Start the FastAPI server

```bash
uvicorn routers:app --reload
```

*(Note: If your FastAPI `app` instance is initialized inside another entry file, replace `routers:app` with `<filename>:app`.)*

Open your browser and navigate to:

- **API Root:** `http://127.0.0.1:8000`
- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`

---

# 🔄 System Workflow

```text
Incoming Transit Request
        ↓
FastAPI Router (routers.py)
        ↓
Model Validation (moduels.py)
        ↓
Transit Service Rules (services.py)
        ↓
Repository & Database (repository.py → database.py)
        ↓
Validated JSON Response
```

---

# 📊 System Evaluation

The Intercity Bus Route system is evaluated using:

## Architectural Separation

Verifies strict layering across routers, services, repositories, and database modules.

---

## Data & Schema Integrity

Ensures valid route, schedule, and booking payloads via structured models (`moduels.py`).

---

## API Response Latency

Measures fast query turnaround for route lookups and schedule operations.

---

# 🌐 Repository Visibility

This is a **Public Repository**.

The source code, layered FastAPI backend (`routers.py`, `services.py`, `repository.py`, `database.py`), and domain models are open for portfolio review and demonstration.

---

# 🚀 Future Improvements

Future upgrades:

- Interactive Streamlit passenger booking & route planner UI
- Real-time GPS bus tracking & live ETA updates
- Dynamic seat map selection and QR e-ticket generation
- Payment gateway integration for online ticket checkout
- Cloud deployment with Docker & PostgreSQL

---

# 👨‍💻 Developed By
 FastAPI + Layered Architecture Intercity Bus Route System Built ❤️ by <a href="https://github.com/IleeshaUdari"><strong>M.G.Ileesha Udari Sasmitha</strong></a>
````[cite: 17]
