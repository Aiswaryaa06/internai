🚀 InternAI – Internship Finder Web App

InternAI is a full-stack web application that helps students discover, filter, and save internship opportunities easily.
The project is built with a clean UI, RESTful backend, and a scalable architecture suitable for real-world use.

📌 Features
Core Features

🔍 Search internships by role, location, or tech stack

🎯 Filter internships (Remote / Onsite, Paid / Unpaid)

⭐ Bookmark internships

📂 View saved internships

🔗 RESTful API backend

Optional / Upcoming Features

🔐 User authentication (Login / Signup)

🤖 Recommended internships

🛠 Admin panel to add/manage internships

☁️ Deployment (Render / Vercel)

🧑‍🤝‍🧑 Team

Backend: Aiswaryaa

Frontend: Sharon

🛠 Tech Stack
Frontend

React

Tailwind CSS

Backend

Flask (Python)

Flask-CORS

SQLAlchemy

Database

SQLite

📁 Project Structure
internai-backend/
│
├── app.py              # Main Flask application
├── config.py           # App configuration
├── models.py           # Database models
├── seed.py             # Sample data seeding
├── requirements.txt    # Python dependencies
├── database/
│   └── internai.db     # SQLite database
├── routes/
│   ├── internships.py  # Internship APIs
│   └── bookmarks.py    # Bookmark APIs
├── utils/
│   └── helpers.py      # Utility functions
└── venv/               # Virtual environment
🔗 API Endpoints
Internships

GET /internships – Get all internships

GET /internships?role=&location=&tech= – Search internships

Bookmarks

POST /bookmarks – Save an internship

GET /bookmarks – View saved internships

(Auth endpoints will be added later)

⚙️ Setup Instructions (Backend)
1️⃣ Clone the Repository
git clone https://github.com/your-username/internai.git
cd internai-backend
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run the Server
python app.py

Server will start at:

http://localhost:5000
🧪 Testing APIs

Use tools like:

Thunder Client (VS Code)

Postman

Test endpoints such as:

GET http://localhost:5000/internships
🎯 Project Goal

This project is built as a resume-ready full-stack application, focusing on:

Clean architecture

RESTful API design

Team collaboration

Real-world problem solving

📌 Future Improvements

JWT authentication

Pagination & sorting

Internship recommendation system

Production deployment

📄 License

This project is for educational purposes.
