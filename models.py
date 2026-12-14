from sqlalchemy import Column, Integer, String
from database import Base


class UserModel(Base):
    __tablename__ = "user"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    name = Column(String(100), nullable=False)

    email = Column(
        String(255),
        nullable=False,
        unique=True
    )

    password_hash = Column(
        String(255),
        nullable=True
    )