# model/detalii_comanda.py
from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from model.base import Base

class DetaliiComanda(Base):
    __tablename__ = 'detalii_comanda'

    id = Column(Integer, primary_key=True)
    comanda_id = Column(Integer, ForeignKey('comenzi.id'))
    produs_id = Column(Integer, ForeignKey('produse.id'))
    cantitate = Column(Integer)

    comanda = relationship("Comanda", back_populates="detalii")
    produs = relationship("Produs")

    def __repr__(self):
        return f"<DetaliuComanda(comanda_id={self.comanda_id}, produs_id={self.produs_id}, cantitate={self.cantitate})>"
