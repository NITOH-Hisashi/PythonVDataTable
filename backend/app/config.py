from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    MYSQL_DATABASE: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str

    DB_HOST: str
    DB_PORT: int

    API_HOST: str
    API_PORT: int

    class Config:
        env_file = ".env"


settings = Settings()
