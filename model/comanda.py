# model/comanda.py
from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from model.base import Base
from datetime import datetime
from model.detalii_comanda import DetaliiComanda

class Comanda(Base):
    __tablename__ = 'comenzi'

    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey('clienti.id'))
    data = Column(DateTime, default=datetime.utcnow)

    client = relationship("Client", backref="comenzi")
    detalii = relationship(DetaliiComanda, back_populates="comanda")

    def __repr__(self):
        return f"<Comanda(id={self.id}, client_id={self.client_id}, data={self.data})>"
