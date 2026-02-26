from flask import Blueprint, request, jsonify
from models import db, Bookmark

bookmark_bp = Blueprint("bookmark_bp", __name__)

@bookmark_bp.route("/bookmarks", methods=["POST"])
def add_bookmark():
    data = request.get_json()

    bookmark = Bookmark(
        user_id=data["user_id"],
        internship_id=data["internship_id"]
    )

    db.session.add(bookmark)
    db.session.commit()

    return jsonify({"message": "Internship bookmarked"}), 201