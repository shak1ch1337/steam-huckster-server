#!/usr/bin/python3


#   Import libraries


from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv


#   Load data from .env


load_dotenv()


#   Create settings class


class Settings(BaseSettings):
    #   Server data
    address: SecretStr
    port: SecretStr
    #   Telegram data
    api_id: SecretStr
    api_hash: SecretStr
    url_channel: SecretStr


    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra = "ignore"
    )


myConfigReader = Settings()
