
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Date,
    JSON
)

from sqlalchemy.sql import func
from app.database import Base


# Table 1: Upload details
class Upload(Base):
    __tablename__ = "uploads"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255), nullable=False)

    total_records = Column(Integer, default=0)

    valid_records = Column(Integer, default=0)

    invalid_records = Column(Integer, default=0)

    uploaded_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# Table 2: Valid records
class ValidRecord(Base):
    __tablename__ = "valid_records"

    id = Column(Integer, primary_key=True, index=True)

    upload_id = Column(
        Integer,
        ForeignKey("uploads.id"),
        nullable=False
    )

    name = Column(String(100), nullable=False)

    email = Column(String(255), nullable=False)

    phone = Column(String(20), nullable=False)

    date = Column(Date, nullable=False)


# Table 3: Invalid records
class InvalidRecord(Base):
    __tablename__ = "invalid_records"

    id = Column(Integer, primary_key=True, index=True)

    upload_id = Column(
        Integer,
        ForeignKey("uploads.id"),
        nullable=False
    )

    row_number = Column(Integer)

    raw_data = Column(JSON, nullable=False)

    errors = Column(JSON, nullable=False)
