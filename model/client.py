# model/client.py
from sqlalchemy import Column, Integer, String
from model.base import Base

class Client(Base):
    __tablename__ = 'clienti'

    id = Column(Integer, primary_key=True)
    nume = Column(String)
    prenume = Column(String)
    email = Column(String, unique=True)
    parola = Column(String)

    def __repr__(self):
        return f"<Client(id={self.id}, nume='{self.nume}', email='{self.email}')>"
