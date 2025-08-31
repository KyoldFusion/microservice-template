# app/models/models.py
from ..config.db import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Index
from sqlalchemy.dialects.postgresql import UUID as PGUUID  # <-- add this
import uuid


class User(Base):
    __tablename__ = "users"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    roles: Mapped[str] = mapped_column(String(64), nullable=False, default="USER")