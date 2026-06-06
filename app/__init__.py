from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "请先登录"


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from app.models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.routes.merchants import merchants_bp
    from app.routes.equipment import equipment_bp
    from app.routes.tickets import tickets_bp
    from app.routes.events import events_bp
    from app.routes.complaints import complaints_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(merchants_bp, url_prefix="/merchants")
    app.register_blueprint(equipment_bp, url_prefix="/equipment")
    app.register_blueprint(tickets_bp, url_prefix="/tickets")
    app.register_blueprint(events_bp, url_prefix="/events")
    app.register_blueprint(complaints_bp, url_prefix="/complaints")

    return app
