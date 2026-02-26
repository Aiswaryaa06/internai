from flask import Blueprint, jsonify, request
from models import Internship

internship_bp = Blueprint("internship_bp", __name__)

@internship_bp.route("/api/internships", methods=["GET"])
def get_internships():
    role = request.args.get("role")
    location = request.args.get("location")
    remote = request.args.get("remote")
    paid = request.args.get("paid")

    query = Internship.query

    if role:
        query = query.filter(Internship.title.ilike(f"%{role}%"))

    if location:
        query = query.filter(Internship.location.ilike(f"%{location}%"))

    if remote:
        query = query.filter(Internship.is_remote == (remote.lower() == "true"))

    if paid:
        query = query.filter(Internship.is_paid == (paid.lower() == "true"))

    internships = query.all()

    data = []
    for i in internships:
        data.append({
            "id": i.id,
            "title": i.title,
            "company": i.company,
            "location": i.location,
            "tech_stack": i.tech_stack,
            "is_remote": i.is_remote,
            "is_paid": i.is_paid,
            "description": i.description
        })

    return jsonify(data)