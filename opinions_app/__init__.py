# opinions_app/__init__.py
# Конструктор пакета

from flask import Flask
from flask_migrate import Migrate
from .models import db
from settings import Config

config = Config()
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = config.SQLALCHEMY_DATABASE_URI
app.config['SECRET_KEY'] = config.SECRET_KEY

db.init_app(app)
migrate = Migrate(app, db)


from . import cli_commands
from . import error_handlers
from . import views
