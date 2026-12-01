from pydantic_settings import BaseSettings


# This class loads secret values from the environment so the app can connect to the database and sign JWT tokens safely.
class Settings(BaseSettings):
    database_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # This tells Pydantic to read values from the local .env file during development.
    class Config:
        env_file = ".env"


# This shared settings object is imported everywhere the app needs configuration values.
settings = Settings()
