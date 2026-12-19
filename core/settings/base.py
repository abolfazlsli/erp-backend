from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class Setting(BaseSettings):
    is_dev : bool = True
    
    docs: str = "/docs"
    app_title: str = "FastAPI Project"
    version: str = "1.0.0"

    secret_key : str
    algorithm : str

    db_name: str
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str
    db_password: str

    model_config = SettingsConfigDict(
        env_file=".env.dev",
        env_file_encoding="utf-8"
    )

    @property
    def database_url(self) -> str:
        return URL.create(
            drivername="postgresql+psycopg2",
            username=self.db_user,
            password=self.db_password,
            host=self.db_host,
            port=self.db_port,
            database=self.db_name
        ).render_as_string(hide_password=False)


settings = Setting()