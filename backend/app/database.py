from sqlalchemy import create_engine

from config import settings

DATABASE_URL = (
    f"mysql+pymysql://"
    f"{settings.MYSQL_USER}:"
    f"{settings.MYSQL_PASSWORD}@"
    f"{settings.DB_HOST}:"
    f"{settings.DB_PORT}/"
    f"{settings.MYSQL_DATABASE}"
)

engine = create_engine(DATABASE_URL)
