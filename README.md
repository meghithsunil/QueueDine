# QueueDine
### Smart Restaurant Queue Management & Automatic Table Allocation System

QueueDine is a web-based restaurant management application developed using Python and Django. It is designed to streamline customer queue management and optimize restaurant table allocation through an automated approach.

The system organizes customer entries, generates unique queue numbers, monitors table availability, and assigns suitable tables based on customer group size and available capacity.

## Overview

Managing restaurant queues and allocating tables manually can result in inefficient operations, extended waiting times, and difficulties in tracking table availability.

QueueDine addresses these challenges through a centralized management platform that integrates queue monitoring and automated table allocation into a structured workflow.

## Key Features

- **Automated Queue Management** – Organizes customer entries and maintains an ordered waiting list.
- **Unique Queue Number Generation** – Generates individual queue numbers for customer identification and tracking.
- **Intelligent Table Allocation** – Selects suitable available tables according to customer group size and table capacity.
- **Table Status Management** – Tracks table availability and occupancy.
- **Centralized Management Dashboard** – Provides staff with an interface to manage queues and table assignments.
- **Daily Customer Statistics** – Supports monitoring of customer activity and restaurant operations.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Django |
| Frontend | HTML5, CSS3 |
| Database | MySQL |
| Database Integration | Django ORM |
| Development Environment | Visual Studio Code |

## System Workflow

1. **Customer Registration** – Customer details and group size are entered into the system.
2. **Queue Generation** – A unique queue number is generated.
3. **Waiting List Management** – Customer entries are maintained in an organized queue.
4. **Table Availability Check** – The system identifies available tables and their capacities.
5. **Automatic Allocation** – A suitable table is selected based on customer group size.
6. **Status Update** – Queue entries and table statuses are updated following allocation.

## Installation & Setup

### Prerequisites

- Python 3.x
- MySQL Server
- pip
- Git

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd restaurant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install django mysqlclient
```

*Install the database driver matching your actual Django MySQL configuration.*

### 6. Configure MySQL

Create a MySQL database for QueueDine and configure the database connection in Django's `settings.py`.

Update the database name, username, password, host and port according to your local MySQL configuration.

### 7. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

### 9. Access the Application

```text
http://127.0.0.1:8000/
```

## Project Objective

The primary objective of QueueDine is to improve restaurant operational efficiency by automating queue organization and table allocation. The application aims to reduce manual coordination, improve table utilization, and provide a more structured restaurant management experience.

## Future Enhancements

- Advanced queue prioritization mechanisms.
- Enhanced restaurant analytics and reporting.
- Improved customer-facing queue tracking.
- Further optimization of table allocation strategies.

## Author

**Meghith Sunil T.**

---

*QueueDine – Making Restaurant Queue Management Smarter and More Efficient.*