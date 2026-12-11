from collections.abc import Generator
from typing import Annotated
from urllib.parse import quote_plus

from fastapi import Depends
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker


# 1. Load & validate DB credentials from .env
class Settings(BaseSettings):
    db_user: str
    db_password: str
    db_host: str
    db_port: int = 5432
    db_name: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def database_url(self) -> str:
        safe_password = quote_plus(self.db_password)
        return (
            f"postgresql+psycopg://{self.db_user}:{safe_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}?sslmode=require"
        )


settings = Settings()

# 2. Create SQLAlchemy Engine & Session factory
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# 3. FastAPI Dependency for DB Session
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DbSession = Annotated[Session, Depends(get_db)]

# # 4. Example FastAPI Route using Raw SQL
# app = FastAPI()


# @app.get("/users")
# def get_all_users(db: DbSession):
#     # .mappings().all() returns rows as clean dict-like objects
#     rows = db.execute(text('SELECT * FROM "user"')).mappings().all()
#     return {"status": 200, "data": rows}


# @app.get("/users/{user_id}")
# def get_user_by_id(user_id: int, db: DbSession):
#     # Always pass parameters via dictionary (:user_id) to prevent SQL injection
#     row = (
#         db.execute(
#             text('SELECT id, name, address FROM "user" WHERE id = :user_id'),
#             {"user_id": user_id},
#         )
#         .mappings()
#         .first()
#     )
#     if not row:
#         return {"status": 404, "data": None}
#     return {"status": 200, "data": row}

