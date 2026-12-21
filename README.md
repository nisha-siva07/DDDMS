🏥 DDDMS – District Doctor Database Management System

🚀 A full-stack healthcare management application built using Python, Flask and MySQL to simplify doctor discovery, patient information management and appointment scheduling.

📌 Project Overview

DDDMS is designed to provide a centralized platform for organizing healthcare information. It includes backend APIs, database models and a web interface for managing doctor profiles, patient records, appointments and reviews.

✨ Key Features

- 🔐 User Authentication – User registration and login with password hashing.
- 👨‍⚕️ Doctor Management – Retrieve doctor profiles and availability.
- 🧑‍🤝‍🧑 Patient Management – Manage and retrieve patient information.
- 📅 Appointment Scheduling – Book appointments and check doctor time-slot availability.
- ⭐ Review Management – Retrieve doctor reviews and calculate average ratings.
- 🔗 REST APIs – Structured JSON responses for application operations.
- 🎨 Responsive Frontend – HTML, CSS and JavaScript-based interface.

🛠️ Technology Stack

Category| Technologies
🐍 Backend| Python, Flask
🗄️ Database| MySQL
🔄 ORM| Flask-SQLAlchemy
💻 Frontend| HTML5, CSS3, JavaScript
🔌 Database Driver| PyMySQL
🌿 Version Control| Git, GitHub
🧪 Testing| Pytest
🚀 Deployment Server| Gunicorn

📂 Project Structure

DDDMS/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   ├── __init__.py
│   └── extensions.py
│
├── database/
│   └── schema.sql
│
├── tests/
│   └── test_app.py
│
├── .env.example
├── .gitignore
├── config.py
├── requirements.txt
├── run.py
└── README.md

⚙️ Installation and Setup

1️⃣ Clone the Repository

git clone https://github.com/nisha-siva07/DDDMS.git
cd DDDMS

2️⃣ Create a Virtual Environment

python -m venv venv

Activate the environment:

Windows

venv\Scripts\activate

Linux / macOS

source venv/bin/activate

3️⃣ Install Dependencies

pip install -r requirements.txt

4️⃣ Configure Environment Variables

Create a ".env" file using ".env.example" as a reference.

SECRET_KEY=your-secure-secret-key
DATABASE_URL=mysql+pymysql://root:your_password@localhost/dddms

5️⃣ Set Up the Database

Execute the SQL script:

database/schema.sql

Make sure your MySQL server is running and the database credentials are correct.

6️⃣ Run the Application

python run.py

🌐 Open your browser:

http://127.0.0.1:5000/

🔗 API Endpoints

Method| Endpoint| Description
POST| "/auth/register"| 👤 Register a user
POST| "/auth/login"| 🔐 User login
GET| "/doctors/"| 👨‍⚕️ List available doctors
GET| "/doctors/<id>"| 🩺 Doctor details
GET| "/patients/<id>"| 🧑 Patient details
POST| "/appointments/"| 📅 Book appointment
GET| "/appointments/<id>"| 📋 Appointment details
GET| "/reviews/doctor/<id>"| ⭐ Doctor reviews
GET| "/admin/status"| ⚙️ Admin module status
GET| "/health"| ❤️ Application health check

🧪 Testing

Run automated tests using:

pytest

📊 Project Status

🚧 Currently Under Development

The project is being developed with a focus on backend functionality, database integration, frontend development and application security.

🔮 Future Enhancements

- 🔒 Secure session or token-based authentication.
- 👥 Role-based access control.
- 📊 Doctor and patient dashboards.
- 📅 Appointment cancellation and management.
- ⭐ Review submission and moderation.
- 🔄 Automated testing and CI/CD integration.
- ☁️ Cloud deployment and monitoring.

👩‍💻 Author

Nisha Sivakumar

🎓 B.Sc. Computer Science
💻 Aspiring DevOps Engineer

🔗 GitHub: "nisha-siva07" (https://github.com/nisha-siva07)

---

⭐ Developed as a practical full-stack application to explore healthcare management, backend development and database integration.