from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.db.database import Base

from datetime import datetime

import uuid


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    role = Column(String, nullable=False)

    producer_profile = relationship(
        "Producer",
        back_populates="user",
        uselist=False
    )


class Producer(Base):
    __tablename__ = "producers"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    energy_source = Column(String, nullable=False)

    location = Column(String, nullable=False)

    capacity_kw = Column(Integer, nullable=False)

    verified = Column(Boolean, default=False)

    user = relationship(
        "User",
        back_populates="producer_profile"
    )

from sqlalchemy import DateTime, Float
from datetime import datetime

class EnergyGeneration(Base):
    __tablename__ = "energy_generation"

    id = Column(Integer, primary_key=True, index=True)

    producer_id = Column(
        Integer,
        ForeignKey("producers.id")
    )

    energy_generated_kwh = Column(
        Float,
        nullable=False
    )

    generation_timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    carbon_offset_kg = Column(
        Float,
        nullable=False
    )

    verified = Column(
        Boolean,
        default=False
    )

    producer = relationship("Producer")

class EnergyToken(Base):
    __tablename__ = "energy_tokens"

    id = Column(Integer, primary_key=True, index=True)

    generation_id = Column(
        Integer,
        ForeignKey("energy_generation.id")
    )

    producer_id = Column(
        Integer,
        ForeignKey("producers.id")
    )

    token_amount = Column(
        Float,
        nullable=False
    )

    token_value_kwh = Column(
        Float,
        nullable=False
    )

    minted_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    status = Column(
        String,
        default="minted"
    )

    generation = relationship("EnergyGeneration")

    producer = relationship("Producer")

class TokenTransaction(Base):
    __tablename__ = "token_transactions"

    id = Column(Integer, primary_key=True, index=True)

    token_id = Column(
        Integer,
        ForeignKey("energy_tokens.id")
    )

    sender = Column(
        String,
        nullable=False
    )

    receiver = Column(
        String,
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    transaction_hash = Column(
        String,
        unique=True,
        default=lambda: str(uuid.uuid4())
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    status = Column(
        String,
        default="completed"
    )

    token = relationship("EnergyToken")