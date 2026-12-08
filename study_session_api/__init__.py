from flask import Flask
from .extensions import db, migrate
from .routes import routes_bp
from config import config_by_name


def create_app(config_name):
    app = Flask(__name__)

    config_class = config_by_name[config_name]
    app.config.from_object(config_class)
    print("DB URI is:", app.config["SQLALCHEMY_DATABASE_URI"])

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(routes_bp)
    
    return app   

if __name__ == "__main__":
    app = create_app("development")
    print("DB URI is:", app.config["SQLALCHEMY_DATABASE_URI"])      