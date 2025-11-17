📝 Task Management Web App (Django)

A simple and user-friendly Task Management Application built using Django, HTML, CSS, and template inheritance.
This project implements complete CRUD operations, along with soft delete, restore, and history tracking features.

🚀 Features
✅ CRUD Operations

Create – Add new tasks with:

Task Name

Task Description

Deadline

Read – Display all active tasks on the Home page

Update – Update task details via the Add Task page (with pre-filled values)

Delete – Soft delete tasks; removed tasks move to the History page

🗂️ History (Soft Delete) Module

Deleted tasks are stored in a History Page

Each task in History has:

Restore option

Permanent Delete option

Additional actions:

Restore All tasks

Delete All tasks

🎨 Frontend & UI

Clean and responsive layout using HTML & CSS

Template inheritance used for:

Navbar

Footer

Base layout

Reusable templates for easy scaling and maintenance

🏗️ Tech Stack
Technology	Purpose
Django	Backend framework
Python	Business logic & server-side processing
HTML & CSS	UI Design
SQLite / PostgreSQL (optional)	Database
Template Inheritance	Clean and modular UI
📁 Project Structure
taskmanager/
│
├── taskapp/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── add_task.html
│   │   ├── history.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│
├── taskmanager/
│   ├── settings.py
│   ├── urls.py
│
├── db.sqlite3
└── manage.py

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/task-manager.git
cd task-manager

2️⃣ Create Virtual Environment
python -m venv venv

venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Migrations
python manage.py migrate

5️⃣ Start Development Server
python manage.py runserver

6️⃣ Open in Browser
http://127.0.0.1:8000/

🛠️ Core Functionalities Explained
🔹 Soft Delete Mechanism

Instead of permanently removing tasks, deleted tasks are moved to a separate model/table or flagged as deleted.

🔹 Restore Feature

Users can bring back soft-deleted tasks with one click.

🔹 Full CRUD Workflow

Django views + models + forms handle the entire task lifecycle.

🔹 Template Inheritance

base.html acts as a parent template, giving consistent design and cleaner code.

📽️ Demo & Screenshots

📹 Video Demo:
🔗 GitHub Repository:

(Add links after uploading)

📌 Future Enhancements (Optional)

User authentication system

Priority levels (High/Medium/Low)

Search & filter tasks

Email reminders for deadlines

Mobile-friendly UI redesign

🙌 Contributions

Feel free to fork this repository, submit issues, or make pull requests. Contributions are always welcome!

📧 Contact

If you’d like to connect or share feedback:
Your Name
📍 India
📧 your-email@example.com

🔗 LinkedIn: https://www.linkedin.com/in/khyathi-vardhan-reddy-778247313/
