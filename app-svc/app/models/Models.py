from sqlalchemy.sql.sqltypes import Boolean
from ..config.db import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Index
from sqlalchemy.dialects.postgresql import UUID as PGUUID  # <-- add this
import uuid


class Application(Base):
    __tablename__ = "applications"
    __table_args__ = (
        Index("ix_apps_user", "user_id"),
        Index("ix_apps_company", "company"),
        Index("ix_apps_role", "job_role"),
    )

    id: Mapped[uuid.UUID] = mapped_column(PGUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(PGUUID(as_uuid=True), nullable=False)  # from JWT sub
    company: Mapped[str] = mapped_column(String(200), nullable=False)
    job_role: Mapped[str] = mapped_column(String(200), nullable=False)
    applied: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
