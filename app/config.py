# from pydantic_settings import BaseSettings   # ✅ Correct for Pydantic v2


# class Settings(BaseSettings):
#     database_hostname: str
#     database_port: str
#     database_password:str
#     database_name: str
#     database_username: str
#     secret_key: str
#     algorithm: str
#     access_token_expiry_minutes: int

#     class Config:
#         env_file = ".env"
#         case_sensitive = False

# settings = Settings()

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_HOSTNAME: str
    DATABASE_PORT: str
    DATABASE_PASSWORD: str
    DATABASE_NAME: str
    DATABASE_USERNAME: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRY_MINUTES: int

    class Config:
        env_file = ".env"


settings = Settings()

# from pydantic_settings import BaseSettings
# from dotenv import load_dotenv
# import os

# # Explicitly load .env file
# env_path = os.path.join(os.path.dirname(__file__), ".env")
# print(f"Looking for .env file at: {env_path}")
# print(f"Does .env file exist? {os.path.exists(env_path)}")
# load_dotenv(env_path)

# # Debug: Print specific environment variables
# print("DATABASE_HOSTNAME:", os.getenv("DATABASE_HOSTNAME"))
# print("DATABASE_PORT:", os.getenv("DATABASE_PORT"))
# print("DATABASE_NAME:", os.getenv("DATABASE_NAME"))

# class Settings(BaseSettings):
#     DATABASE_HOSTNAME: str
#     DATABASE_PORT: str
#     DATABASE_PASSWORD: str
#     DATABASE_NAME: str
#     DATABASE_USERNAME: str
#     SECRET_KEY: str
#     ALGORITHM: str
#     ACCESS_TOKEN_EXPIRY_MINUTES: int

#     class Config:
#         env_file = ".env"
#         env_file_encoding = "utf-8"

# settings = Settings()




