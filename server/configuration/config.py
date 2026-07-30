import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    user = os.getenv("DB_USER") # db env variables
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    db_name = os.getenv("DB_NAME")

    S3_ENDPOINT = os.getenv("S3_ENDPOINT") # cloud env
    S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY")
    S3_SECRET_KEY = os.getenv("S3_SECRET_KEY")
    S3_BUCKET = os.getenv("S3_BUCKET")
    