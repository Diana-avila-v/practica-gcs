"""Configuración leída desde variables de entorno (o un archivo .env).

- Si no hay variables DB_*, se usa SQLite (desarrollo local, pruebas y CI).
- Si DB_NAME está definida, se usa PostgreSQL con DB_USER, DB_PASSWORD,
  DB_HOST y DB_PORT.
- SECRET_KEY y DEBUG tienen valores por defecto solo aptos para desarrollo;
  en producción (Render) deben definirse como variables de entorno.
"""
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    secret_key: str = 'django-insecure-clave-solo-para-desarrollo'
    debug: bool = True
    allowed_hosts: str = '*'

    db_name: Optional[str] = None
    db_user: Optional[str] = None
    db_password: Optional[str] = None
    db_host: Optional[str] = 'localhost'
    db_port: int = 5432

    @property
    def use_postgres(self) -> bool:
        return bool(self.db_name)


settings = Settings()
