InternAI – Internship Finder Web App

InternAI is a full-stack web application designed to help students discover, filter, and bookmark internship opportunities efficiently.
The project focuses on clean UI, well-structured APIs, and real-world full-stack development practices.

✨ Key Features

Search internships by role, location, or tech stack

Filter internships (Remote / Onsite, Paid / Unpaid)

Bookmark and view saved internships

RESTful backend API

Clean and responsive UI

🧑‍🤝‍🧑 Team

Backend Development: Aiswaryaa

Frontend Development: Sharon

🛠 Tech Stack

Frontend

React

Tailwind CSS

Backend

Flask

Flask-CORS

SQLAlchemy

Database

SQLite

📁 Backend Folder Structure
internai-backend/
├── app.py               # Flask app entry point
├── config.py            # App configuration
├── models.py            # Database models
├── seed.py              # Sample data seeding
├── requirements.txt     # Python dependencies
│
├── routes/
│   ├── internships.py   # Internship APIs
│   └── bookmarks.py     # Bookmark APIs
│
├── database/
│   └── internai.db      # SQLite database
│
└── venv/                # Virtual environment
🔗 API Endpoints
Internships

GET /internships – Fetch all internships

GET /internships?role=&location=&tech= – Search internships

Bookmarks

POST /bookmarks – Bookmark an internship

GET /bookmarks – View bookmarked internships

⚙️ Backend Setup
1. Clone the Repository
git clone https://github.com/your-username/internai.git
cd internai-backend
2. Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install Dependencies
pip install -r requirements.txt
4. Run the Server
python app.py

Server runs at:

http://localhost:5000
🧪 API Testing

APIs can be tested using:

Thunder Client

Postman

Example:

GET http://localhost:5000/internships
🎯 Project Objective

To build a resume-ready full-stack application that demonstrates:

Clean code and folder structure

REST API design

Team collaboration

Practical problem solving

🚀 Planned Enhancements

User authentication (JWT)

Internship recommendations

Admin dashboard

Deployment (Render / Vercel)

📄 License

This project is developed for educational and learning purposes.
