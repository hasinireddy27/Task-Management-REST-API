import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv()

password = quote_plus(os.getenv("DB_PASSWORD", ""))

class Config:
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://root:{password}@localhost:3306/task_management"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False