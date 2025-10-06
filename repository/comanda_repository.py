from sqlalchemy.orm import Session
from model.comanda import Comanda

class ComandaRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Comanda).all()

    def get_by_id(self, comanda_id):
        return self.session.query(Comanda).get(comanda_id)

    def add(self, comanda: Comanda):
        self.session.add(comanda)
        self.session.commit()

    def update(self, comanda: Comanda):
        self.session.commit()

    def delete(self, comanda_id):
        comanda = self.get_by_id(comanda_id)
        if comanda:
            self.session.delete(comanda)
            self.session.commit()

    def get_by_client(self, client_id):
        return self.session.query(Comanda).filter_by(client_id=client_id).all()