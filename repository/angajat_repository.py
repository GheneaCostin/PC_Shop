from sqlalchemy.orm import Session
from model.angajat import Angajat

class AngajatRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Angajat).all()

    def get_by_id(self, angajat_id):
        return self.session.query(Angajat).get(angajat_id)

    def add(self, angajat: Angajat):
        self.session.add(angajat)
        self.session.commit()

    def update(self, angajat: Angajat):
        self.session.commit()

    def delete(self, angajat_id):
        angajat = self.get_by_id(angajat_id)
        if angajat:
            self.session.delete(angajat)
            self.session.commit()

    def get_by_email(self, email):
        return self.session.query(Angajat).filter_by(email=email).first()
