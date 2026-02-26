from flask import Flask
from flask_cors import CORS
from models import db
import config
from routes.internship_routes import internship_bp
from routes.auth_routes import auth_bp
from routes.bookmark_routes import bookmark_bp



app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)
CORS(app)


app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(internship_bp, url_prefix="/api")
app.register_blueprint(bookmark_bp, url_prefix="/api")


with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "Backend running"

if __name__=="__main__":
    app.run(debug=True)

