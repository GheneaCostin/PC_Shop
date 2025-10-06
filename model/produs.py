# model/produs.py
from sqlalchemy import Column, Integer, String, Float
from model.base import Base

class Produs(Base):
    __tablename__ = 'produse'

    id = Column(Integer, primary_key=True)
    denumire = Column(String)
    pret = Column(Float)
    stoc = Column(Integer)

    def __repr__(self):
        return f"<Produs(id={self.id}, denumire='{self.denumire}', pret={self.pret}, stoc={self.stoc})>"
