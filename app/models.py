from flask_login import current_user
from flask import redirect, url_for 
from flask_login import UserMixin
from .extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True ,nullable=False)

    """segun el error es aqui en este string que era 100 ya que el hash es mas de 100 por eso lo puse 255 """
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20))
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password, password)