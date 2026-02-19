from flask import Flask
from extensions import db
from routes.auth import auth_bp
from routes.search import search_bp

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "postgresql://ubuntu:ayambawang@localhost:5432/my_db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "super-secret-key-change-in-production"

    db.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(search_bp)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
