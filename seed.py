from app import app
from models import db, Internship

with app.app_context():
    internship1 = Internship(
        title="Frontend Intern",
        company="Google",
        location="Remote",
        tech_stack="React, Tailwind",
        is_remote=True,
        is_paid=True,
        description="Work on modern UI components"
    )

    internship2 = Internship(
        title="Backend Intern",
        company="Microsoft",
        location="Bangalore",
        tech_stack="Python, Flask",
        is_remote=False,
        is_paid=True,
        description="Build REST APIs"
    )

    db.session.add_all([internship1, internship2])
    db.session.commit()

    print("Internships added successfully!")