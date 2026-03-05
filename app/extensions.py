from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_admin import Admin
"""se aumento para la migraciones""" 
from flask_migrate import Migrate 

db = SQLAlchemy()
login_manager = LoginManager()
admin = Admin(name="Panel Administrador")

"""se agrego"""
migrate = Migrate()

""" se modifico :login_manager.login_view = "login"""
login_manager.login_view = "auth.login"