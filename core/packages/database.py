
from datetime import datetime
from uuid import uuid4  , UUID
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Index,
    Text,
    String,
    DateTime,
    ForeignKey ,
    UnaryExpression ,
    CheckConstraint ,
    UniqueConstraint ,
    create_engine,
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Numeric,
    or_
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    sessionmaker,
    mapped_column,
    relationship
)

from core.settings.base import settings
from core.packages.enums import *


# Database Engine
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)


# Session Factory
SessionLocal = sessionmaker(
    bind=engine,
    class_=Session,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


# Declarative Base
class Base(DeclarativeBase):
    pass


# Reusable Base Model
class BasicTable(Base):
    __abstract__ = True

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    public_id: Mapped[str] = mapped_column(
        String(36),
        unique=True,
        default=lambda: str(uuid4()),
        index=True,
    )

    status: Mapped[StatusEnum] = mapped_column(
        Enum(StatusEnum) , 
        default=StatusEnum.pendding,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False,
    )


# Database Dependency
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
