# opinions_app/__init__.py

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


from . import views           # noqa: E402, F401
from . import error_handlers  # noqa: E402, F401
from . import cli_commands    # noqa: E402, F401
