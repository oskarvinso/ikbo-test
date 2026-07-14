from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from app.config import Config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    from app.schemas import ma
    ma.init_app(app)

    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix="/api/auth")

    from app.controllers.requests_controller import bp as requests_bp
    app.register_blueprint(requests_bp, url_prefix="/api/requests")

    from app.controllers.offers_controller import bp as offers_bp
    app.register_blueprint(offers_bp, url_prefix="/api/offers")

    @app.route("/api/health")
    def health():
        return {"status": "ok"}

    return app
