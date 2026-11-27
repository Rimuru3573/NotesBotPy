from sqlalchemy import BigInteger, String, Text, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import StrEnum
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

class Priority(StrEnum):
    low = "low",
    medium = "medium",
    high = "high"


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True)

    note: Mapped[list["Note"]] = relationship(back_populates='users')

class Note(Base):
    __tablename__ = "note"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(64), unique=True)
    text: Mapped[str] = mapped_column(Text)
    priority: Mapped[Priority] = mapped_column(Enum(Priority), nullable=False)

    parents_id: Mapped[int] = mapped_column(ForeignKey("users.telegram_id"))
    users: Mapped["Users"] = relationship(back_populates="note")