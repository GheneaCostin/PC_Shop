from sqlalchemy.orm import Session
from model.detalii_comanda import DetaliiComanda

class DetaliiComandaRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(DetaliiComanda).all()

    def get_by_id(self, detalii_id):
        return self.session.query(DetaliiComanda).get(detalii_id)

    def add(self, detalii: DetaliiComanda):
        self.session.add(detalii)
        self.session.commit()

    def update(self, detalii: DetaliiComanda):
        self.session.commit()

    def delete(self, detalii_id):
        detalii = self.get_by_id(detalii_id)
        if detalii:
            self.session.delete(detalii)
            self.session.commit()
