"""
ThemePhrase association model for many-to-many relationship between Theme and Phrase.
"""
from sqlalchemy import Column, Integer, ForeignKey
from database import Base


class ThemePhrase(Base):
    """
    Association table for many-to-many relationship between Theme and Phrase.
    """
    __tablename__ = "theme_phrase"

    theme_id = Column(Integer, ForeignKey('themes.id'), primary_key=True)
    phrase_id = Column(Integer, ForeignKey('phrases.id'), primary_key=True)

    def __repr__(self):
        return f"<ThemePhrase(theme_id={self.theme_id}, phrase_id={self.phrase_id})>"

