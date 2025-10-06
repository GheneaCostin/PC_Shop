from sqlalchemy.orm import Session
from model.client import Client

class ClientRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Client).all()

    def get_by_id(self, client_id):
        return self.session.query(Client).get(client_id)

    def add(self, client: Client):
        self.session.add(client)
        self.session.commit()

    def update(self, client: Client):
        self.session.commit()

    def delete(self, client_id):
        client = self.get_by_id(client_id)
        if client:
            self.session.delete(client)
            self.session.commit()

    def get_by_email(self, email):
        return self.session.query(Client).filter_by(email=email).first()