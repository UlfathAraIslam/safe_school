# SafeSchool – School Attendance Management System

A web-based school attendance management platform designed to simplify student arrival and departure tracking and improve communication between teachers, parents, and school administrators.

SafeSchool provides role-based dashboards where teachers can record attendance, parents can monitor their children's attendance, and school administrators can oversee school activities.

---

## Project Overview

Managing student attendance manually can be time-consuming, and parents may not always know when their children arrive at or leave school.

**SafeSchool** aims to make this process easier through a centralized web application.

The system allows teachers to record student attendance, automatically generates in-app notifications for parents, and provides attendance information through separate dashboards.

## Project Objectives

- Simplify student arrival and departure tracking.
- Help parents stay informed about their children's attendance.
- Provide a centralized platform for attendance records.
- Organize school information through role-based access.
- Improve communication between schools and parents.

## Main Features

### 1. User Authentication and Role-Based Access

- Secure login using username and password.
- Separate dashboards for different user roles.
- Role-based access control.
- Different permissions for teachers, parents, and school administrators.
- User accounts are managed by the school rather than through public parent self-registration.

### 2. Teacher Dashboard

- View student information.
- View total student count.
- View daily arrival and departure summaries.
- Record student arrival.
- Record student departure.
- Automatically create attendance records.
- Generate parent notifications when attendance is recorded.

### 3. Parent Dashboard

- View registered children.
- Check today's attendance information.
- View arrival and departure status.
- Receive in-app notifications.
- View unread notification count.
- Access attendance history.

### 4. School Admin Dashboard

- View overall school statistics.
- Monitor total students, teachers, and parents.
- View daily attendance summaries.
- Access student management.
- View teacher information.
- Create teacher accounts.
- View parent information.
- Monitor attendance records.
- Access attendance reports.
- View administrator and system settings.

### 5. Attendance Management

- Record student arrival and departure.
- Store attendance timestamps.
- Track which teacher recorded the attendance.
- Maintain attendance history.
- Display attendance records for school administration.

### 6. Notification System

- Automatically generate notifications when a teacher records attendance.
- Connect attendance notifications with the relevant parent and student.
- Display notifications on the parent dashboard.
- Show unread notification count.

*The current implementation uses in-app notifications.*

---

## How SafeSchool Works

The system has three main user roles.

### User Roles and Responsibilities

| User Role | Responsibilities |
|---|---|
| School Admin | Oversees school information and manages teacher accounts |
| Teacher | Records student arrival and departure |
| Parent | Monitors children's attendance and notifications |

### System Workflow

1. The school provides user accounts to authorized users.
2. Users log in using their assigned credentials.
3. Teachers access the Teacher Dashboard.
4. Teachers record student arrival or departure.
5. Attendance information is saved in the database.
6. The system automatically creates an in-app notification for the student's parent.
7. Parents log in and check attendance updates.
8. School administrators monitor attendance records and reports.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Web page structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Interactive frontend functionality |
| Python | Backend programming |
| Django | Web framework and application logic |
| PostgreSQL | Relational database |
| Django ORM | Database operations |
| Git & GitHub | Version control and project hosting |

---

## Project Structure

```text
safe_school/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── attendance/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── students/
│   ├── models.py
│   └── ...
│
├── notifications/
│   ├── models.py
│   └── ...
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── templates/
│   ├── accounts/
│   ├── attendance/
│   └── home.html
│
├── static/
│   ├── css/
│   └── ...
│
├── media/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Database Design

SafeSchool uses PostgreSQL as its relational database.

The main application models include:

### User
Stores user account information and role details.

### Student
Stores student information and connects each student to their parent account.

### Attendance
Stores student attendance status, recording time, and the teacher who recorded the attendance.

### Notification
Stores attendance-related notifications associated with parents and students.

### Main Relationships

- One parent can be associated with multiple students.
- Each student belongs to a parent account.
- One student can have multiple attendance records.
- Attendance records are associated with the teacher who recorded them.
- Attendance events generate notifications for the relevant parent.

---

## Screenshots

Screenshots of the SafeSchool application will be added here.

### 1. Homepage

![SafeSchool Homepage](docs/images/homepage.png)

### 2. Login Page

![Login Page](docs/images/login.png)

### 3. Teacher Dashboard

![Teacher Dashboard](docs/images/teacher-dashboard.png)

### 4. Parent Dashboard

![Parent Dashboard](docs/images/parent-dashboard.png)

### 5. School Admin Dashboard

![School Admin Dashboard](docs/images/admin-dashboard.png)

### 6. Teacher Management

![Teacher Management](docs/images/teacher-management.png)

### 7. Attendance Reports

![Attendance Reports](docs/images/attendance-reports.png)

---

## Installation and Setup

Follow these steps to run SafeSchool locally.

### Prerequisites

- Python
- PostgreSQL
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/UlfathAraIslam/safe_school.git
cd safe_school
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and configure the required Django and PostgreSQL settings.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Use the variable names expected by your Django `settings.py`.

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Configure the account's application role as `school_admin` if required by your custom User model.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

---

## Future Improvements

The following features are planned for future development:

- Real-time notifications.
- Email notifications for parents.
- Attendance reports with analytics and visual charts.
- Multiple school schedule management.
- Improved notification management.
- Face recognition or facial scanning for attendance verification.
- Enhanced security and permission management.
- Cloud deployment and production configuration.

---

## Learning Outcomes

Through developing SafeSchool, I gained practical experience in:

- Building a full-stack web application using Django.
- Designing relational database models.
- Implementing authentication and role-based access control.
- Working with PostgreSQL and Django ORM.
- Creating dashboards for different user roles.
- Implementing attendance tracking functionality.
- Connecting attendance records with an in-app notification system.
- Organizing a Django project into multiple applications.

---

## Project Information

**Project Name:** SafeSchool

**Project Type:** School Attendance Management System

**Backend:** Python, Django

**Frontend:** HTML, CSS, JavaScript

**Database:** PostgreSQL

**Developer:** Ulfath Ara Islam

**GitHub:** [UlfathAraIslam](https://github.com/UlfathAraIslam)

---

## License

This project was developed for educational and portfolio purposes.

