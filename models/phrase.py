from sqlalchemy import Column, Enum, Integer, String, DateTime, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
from models.theme_phrase import ThemePhrase


class Phrase(Base):
    __tablename__ = "phrases"
    id = Column(Integer, primary_key=True)
    phrase = Column(String, nullable=False, index=True)
    type = Column(Enum("word", "expression", "idiom", name="phrase_type"), nullable=False, index=True)
    linguistic_info = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Many-to-many relationship with Theme
    themes = relationship("Theme", secondary=ThemePhrase.__table__, back_populates="phrases")

    def __repr__(self):
        return f"<Phrase(id={self.id}, phrase='{self.phrase}', type='{self.type}')>"
