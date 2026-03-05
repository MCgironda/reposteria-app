class Config:
    SECRET_KEY = ' '
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost:3306/db_reposteria'
    """aumentando"""
    SQLALCHEMY_TRACK_MODIFICATIONS = False