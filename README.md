Django SQLite Python HTML CSS CRUD Monolithic Beginner Project

# 👨‍💼 EmployeeCRUD – Employee Management App

A simple monolithic web application to manage employees – built with Django and SQLite as a first hands-on project to learn full CRUD operations from scratch.

## 🚀 Features

✅ Create new employee records  
✅ Read / list all registered employees  
✅ Update existing employee information  
✅ Delete employees from the database  
✅ Built entirely with Django's server-side rendering (no frontend framework)  
✅ Simple, clean styling using plain HTML and CSS  

## 🧰 Tech Stack

| Component      | Purpose                                          |
|-----------------|---------------------------------------------------|
| Django          | Backend framework – handles routing, views, ORM   |
| SQLite          | Lightweight file-based database (`db.sqlite3`)    |
| HTML            | Page structure / templates                        |
| CSS             | Styling (inline in templates)                      |
| Python          | Language the whole project is written in          |

Build tool: `pip` / `venv`  
Python version: 3.14

## 📦 Employee Fields

Each employee record stores:

- Nom (Last name)
- Prénom (First name)
- Email
- Téléphone (Phone number)
- Poste (Position/Job title)
- Date d'embauche (Hire date)

## 📡 Application Routes

| Method | Route                        | Description                          |
|--------|-------------------------------|---------------------------------------|
| GET    | `/`                            | List all employees                    |
| GET/POST | `/ajouter-employe`           | Form to add a new employee            |
| GET/POST | `/modifie-employe/<id>`      | Form to edit an existing employee     |
| GET    | `/supprimer-employe/<id>`     | Delete an employee                    |

## 🛠️ How to Run

**Clone the repository**
```bash
git clone git@github.com:GyzShaNice/FirstPythonCRUD.git
cd FirstPythonCRUD
```

**Create and activate a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Install Django**
```bash
pip install django
```

**Apply migrations to set up the database**
```bash
python manage.py migrate
```

**Run the development server**
```bash
python manage.py runserver
```

**Access the app**

Open your browser and go to:
```
http://127.0.0.1:8000/
```

## 📁 Project Structure (Key Files)

```
CRUDEMPLOYEE
├── manage.py
├── db.sqlite3
├── employe/              → Django project settings (settings.py, urls.py, wsgi.py)
└── users/                → Main app
    ├── models.py         → Employe model (nom, prenom, email, telephone, poste, date_embauche)
    ├── views.py           → list_employe, ajouter_employe, modifier_employe, supprimer_employe
    ├── urls.py            → App-level routes
    └── templates/
        ├── base.html
        ├── list_employe.html
        └── ajout_employe.html
        └── confirmation_sup.html
        └── modifier_employe.html
```

## 📝 Notes

This is a learning project – my first time building a complete CRUD application with Django and SQLite, following the classic monolithic pattern (server renders HTML directly, no separate frontend/API layer). The goal was to understand Django's core building blocks: models, views, templates, URL routing, and the ORM.

## 📄 License

This project is for learning/demonstration purposes – feel free to explore the code.

## 👤 Author

**GyzShaNice**  
Github: [@GyzShaNice](https://github.com/GyzShaNice)
