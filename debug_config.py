from study_session_api import create_app
from dotenv import load_dotenv

load_dotenv()

print("Raw DATABASE_URL from os.getenv:", os.getenv("DATABASE_URL"))

app = create_app("development")
print("DB URI is:", app.config["SQLALCHEMY_DATABASE_URI"])