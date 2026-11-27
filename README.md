# Student Academic Management System

## 1. Project Overview

The **Student Academic Management System** is a web-based application developed using Python, Django, HTML, CSS, JavaScript and MariaDB.

The main purpose of this project is to simplify and centralize academic activities such as student information management, course management, attendance tracking, marks management and academic performance reporting.

The system provides role-based access to three types of users: **Administrator, Faculty and Student**. Each user can access functionalities according to their assigned role.

## 2. Project Objectives

- Maintain student and academic information in a centralized system.
- Manage programmes, courses, semesters, faculty and subjects.
- Allow faculty members to record and monitor student attendance.
- Record internal assessment and examination marks.
- Calculate student percentages and grades.
- Generate academic performance reports.
- Provide different access permissions based on user roles.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| MariaDB | Database management |
| HTML | Webpage structure |
| CSS | Website styling |
| JavaScript | Client-side interactions |
| Bootstrap | Responsive interface styling |
| Git and GitHub | Source code management |

## 4. Project Modules

### 4.1 User Accounts and Authentication

- User login and authentication.
- Custom user model with role management.
- Administrator account creation.
- Role-based dashboard access.

### 4.2 Academic Management

- Programme management.
- Course management.
- Semester management.
- Faculty profile management.
- Student management.
- Subject management.

### 4.3 Attendance Management

- Select subjects and attendance dates.
- Mark students as Present or Absent.
- View attendance history.
- Calculate attendance percentages.
- Identify students with attendance below 75%.

### 4.4 Marks Management

- Enter internal assessment marks.
- Enter examination marks.
- Validate marks against maximum marks.
- Calculate total marks and percentages.
- Calculate grades based on student performance.

### 4.5 Dashboard and Reports

- Display academic dashboard information.
- View student and subject information.
- Generate performance reports.
- Export performance information in CSV format.

## 5. User Roles

### Administrator

- Manage user accounts.
- Manage academic information.
- Access administrative dashboard and reports.

### Faculty

- Access assigned academic information.
- Mark student attendance.
- Manage marks for assigned subjects.

### Student

- View their academic information.
- View their attendance records.
- View their marks and academic performance.

## 6. Project Folder Structure

```text
Student-Academic-Management-System/
│
├── accounts/
├── academics/
├── attendance/
├── marks/
├── reports/
├── config/
├── templates/
├── static/
│
├── manage.py
├── requirements.txt
├── student_academic_management_schema.sql
├── README.md
└── .gitignore
```

## 7. Database

The application uses **MariaDB**, a MySQL-compatible relational database management system.

The database stores information related to:

- User accounts and roles.
- Students and faculty.
- Programmes, courses and semesters.
- Subjects.
- Attendance records.
- Student marks.

The repository includes `student_academic_management_schema.sql`, which contains the database structure, including table definitions and relationships, without the actual database records.

The full database backup is maintained separately and is not included in the repository.

## 8. Installation and Setup

### Prerequisites

- Python installed.
- MariaDB Server installed and running.
- Git installed.
- Required Python packages.

### Step 1: Clone the repository

```bash
git clone https://github.com/shravani-cs/Student-Academic-Management-System.git
```

### Step 2: Open the project folder

```bash
cd Student-Academic-Management-System
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment (Windows)

```powershell
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure MariaDB

- Make sure MariaDB Server is installed and running.
- Create the required project database.
- Configure the database name, username, password, host and port in Django's database settings.
- Keep database passwords and Django secret keys private. Do not commit actual credentials to GitHub.

### Step 7: Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Run the development server

```bash
python manage.py runserver
```

Open the following address in your browser:

http://127.0.0.1:8000/

## 9. Team Contributions

The project was developed collaboratively by the following five team members:

## 9. Team Contributions

The project was developed collaboratively by the following five team members, with responsibilities assigned as follows:

| Team Member | Module / Responsibility |
|---|---|
| Dheeraj Pradhaan | User Accounts and Authentication |
| Stelan Varella | Academic Management |
| Vedant Chandekar | Attendance Management |
| Shravani Jadhav | Marks Management |
| Vignesh Lingudkar | Dashboard and Reports |

Each team member contributed to the development of the Student Academic Management System according to their assigned module and responsibilities.

Each team member contributed to the development of the Student Academic Management System according to their assigned responsibilities.

## 10. Project Conclusion

The Student Academic Management System provides a centralized platform for managing important academic activities. It reduces manual work, organizes student information and helps administrators, faculty members and students access relevant academic information efficiently.

The project demonstrates the practical use of Django, Python, MariaDB and frontend technologies in developing a role-based academic management web application.

## 11. Repository

**GitHub Repository:**

https://github.com/shravani-cs/Student-Academic-Management-System

---

**Project Name:** Student Academic Management System

**Backend Framework:** Django

**Programming Language:** Python

**Database:** MariaDB

**Frontend:** HTML, CSS, JavaScript and Bootstrap

**Version Control:** Git and GitHub
# AcademicHub
# Student Academic Management System

## 1. Project Overview

The **Student Academic Management System** is a web-based application developed using Python, Django, HTML, CSS, JavaScript and MariaDB.

The main purpose of this project is to simplify and centralize academic activities such as student information management, course management, attendance tracking, marks management and academic performance reporting.

The system provides role-based access to three types of users: **Administrator, Faculty and Student**. Each user can access functionalities according to their assigned role.

## 2. Project Objectives

- Maintain student and academic information in a centralized system.
- Manage programmes, courses, semesters, faculty and subjects.
- Allow faculty members to record and monitor student attendance.
- Record internal assessment and examination marks.
- Calculate student percentages and grades.
- Generate academic performance reports.
- Provide different access permissions based on user roles.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| MariaDB | Database management |
| HTML | Webpage structure |
| CSS | Website styling |
| JavaScript | Client-side interactions |
| Bootstrap | Responsive interface styling |
| Git and GitHub | Source code management |

## 4. Project Modules

### 4.1 User Accounts and Authentication

- User login and authentication.
- Custom user model with role management.
- Administrator account creation.
- Role-based dashboard access.

### 4.2 Academic Management

- Programme management.
- Course management.
- Semester management.
- Faculty profile management.
- Student management.
- Subject management.

### 4.3 Attendance Management

- Select subjects and attendance dates.
- Mark students as Present or Absent.
- View attendance history.
- Calculate attendance percentages.
- Identify students with attendance below 75%.

### 4.4 Marks Management

- Enter internal assessment marks.
- Enter examination marks.
- Validate marks against maximum marks.
- Calculate total marks and percentages.
- Calculate grades based on student performance.

### 4.5 Dashboard and Reports

- Display academic dashboard information.
- View student and subject information.
- Generate performance reports.
- Export performance information in CSV format.

## 5. User Roles

### Administrator

- Manage user accounts.
- Manage academic information.
- Access administrative dashboard and reports.

### Faculty

- Access assigned academic information.
- Mark student attendance.
- Manage marks for assigned subjects.

### Student

- View their academic information.
- View their attendance records.
- View their marks and academic performance.

## 6. Project Folder Structure

```text
Student-Academic-Management-System/
│
├── accounts/
├── academics/
├── attendance/
├── marks/
├── reports/
├── config/
├── templates/
├── static/
│
├── manage.py
├── requirements.txt
├── student_academic_management_schema.sql
├── README.md
└── .gitignore
```

## 7. Database

The application uses **MariaDB**, a MySQL-compatible relational database management system.

The database stores information related to:

- User accounts and roles.
- Students and faculty.
- Programmes, courses and semesters.
- Subjects.
- Attendance records.
- Student marks.

The repository includes `student_academic_management_schema.sql`, which contains the database structure, including table definitions and relationships, without the actual database records.

The full database backup is maintained separately and is not included in the repository.

## 8. Installation and Setup

### Prerequisites

- Python installed.
- MariaDB Server installed and running.
- Git installed.
- Required Python packages.

### Step 1: Clone the repository

```bash
git clone https://github.com/shravani-cs/Student-Academic-Management-System.git
```

### Step 2: Open the project folder

```bash
cd Student-Academic-Management-System
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment (Windows)

```powershell
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure MariaDB

- Make sure MariaDB Server is installed and running.
- Create the required project database.
- Configure the database name, username, password, host and port in Django's database settings.
- Keep database passwords and Django secret keys private. Do not commit actual credentials to GitHub.

### Step 7: Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Run the development server

```bash
python manage.py runserver
```

Open the following address in your browser:

http://127.0.0.1:8000/

## 9. Team Contributions

The project was developed collaboratively by the following five team members:

## 9. Team Contributions

The project was developed collaboratively by the following five team members, with responsibilities assigned as follows:

| Team Member | Module / Responsibility |
|---|---|
| Dheeraj Pradhaan | User Accounts and Authentication |
| Stelan Varella | Academic Management |
| Vedant Chandekar | Attendance Management |
| Shravani Jadhav | Marks Management |
| Vignesh Lingudkar | Dashboard and Reports |

Each team member contributed to the development of the Student Academic Management System according to their assigned module and responsibilities.

Each team member contributed to the development of the Student Academic Management System according to their assigned responsibilities.

## 10. Project Conclusion

The Student Academic Management System provides a centralized platform for managing important academic activities. It reduces manual work, organizes student information and helps administrators, faculty members and students access relevant academic information efficiently.

The project demonstrates the practical use of Django, Python, MariaDB and frontend technologies in developing a role-based academic management web application.

**Project Name:** Student Academic Management System

**Backend Framework:** Django

**Programming Language:** Python

**Database:** MariaDB

**Frontend:** HTML, CSS, JavaScript and Bootstrap

**Version Control:** Git and GitHub
# AcademicHub
