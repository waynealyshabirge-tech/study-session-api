import os
from dotenv import load_dotenv

load_dotenv() #make sure .env is loaded before we read DATABASE_URL

class BaseConfig:
      SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL") or "sqlite:///dev.db"
      JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
      
class DevelopmentConfig(BaseConfig):
      pass

class TestingConfig(BaseConfig):
      #things for pytest/ test runs
      #e.g. separate test DB, TESTING = True
      pass

class ProductionConfig(BaseConfig):
      #things for real deployment
      #e.g. DEBUG = False
      pass

config_by_name = {
      "development": DevelopmentConfig,
      "testing": TestingConfig,
      "production": ProductionConfig, 
}