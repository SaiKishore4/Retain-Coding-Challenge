from flask import Flask
from .routes import user_bp
from .db import init_db

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'supersecretkey'
    app.register_blueprint(user_bp)
    init_db()
    return app