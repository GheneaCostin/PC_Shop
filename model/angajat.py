# model/angajat.py
from sqlalchemy import Column, Integer, String
from model.base import Base

class Angajat(Base):
    __tablename__ = 'angajati'

    id = Column(Integer, primary_key=True)
    nume = Column(String)
    prenume = Column(String)
    email = Column(String, unique=True)
    parola = Column(String)

    def __repr__(self):
        return f"<Angajat(id={self.id}, nume='{self.nume}', username='{self.username}')>"
