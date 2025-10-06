from sqlalchemy.orm import Session
from model.produs import Produs

class ProdusRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Produs).all()

    def get_by_id(self, produs_id):
        return self.session.query(Produs).get(produs_id)

    def add(self, produs: Produs):
        self.session.add(produs)
        self.session.commit()

    def update(self, produs: Produs):
        self.session.commit()

    def delete(self, produs_id):
        produs = self.get_by_id(produs_id)
        if produs:
            self.session.delete(produs)
            self.session.commit()

    def adauga(self, produs):
        self.session.add(produs)
        self.session.commit()