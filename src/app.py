from flask import Flask
from src.routes import prodotti_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(prodotti_bp)
    return app