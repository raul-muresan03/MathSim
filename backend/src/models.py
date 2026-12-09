from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, func

from src.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())


class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True)
    session_id = Column(String, unique=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    total_grids = Column(Integer, nullable=False)
    correct = Column(Integer, nullable=False)
    score = Column(Float, nullable=False)
    elapsed_seconds = Column(Integer, default=0)
    details_json = Column(String)
    created_at = Column(DateTime, server_default=func.now())


class SessionData(Base):
    __tablename__ = "session_data"

    session_id = Column(String, primary_key=True)
    data_json = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
