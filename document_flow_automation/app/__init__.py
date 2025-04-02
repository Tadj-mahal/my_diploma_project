from flask import Flask
from flask_migrate import Migrate
from app.config import Config
from app.database import db
from app.models import *
from app.routes import api
from flask_cors import CORS


migrate = Migrate()

def create_app():
    app = Flask(__name__)
    CORS(app)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    
    app.register_blueprint(api, url_prefix='/api')

    with app.app_context():
        db.create_all()

    return app
