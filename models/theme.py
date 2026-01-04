"""
Theme model for the database.
"""
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
from models.theme_phrase import ThemePhrase


class Theme(Base):
    """
    Theme model representing a theme in the database.
    """
    __tablename__ = "themes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Many-to-many relationship with Phrase
    phrases = relationship("Phrase", secondary=ThemePhrase.__table__, back_populates="themes")

    def __repr__(self):
        return f"<Theme(id={self.id}, name='{self.name}')>"

