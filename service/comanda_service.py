from model.comanda import Comanda
from model.detalii_comanda import DetaliiComanda


class ComandaService:
    def __init__(self, comanda_repo):
        self.comanda_repo = comanda_repo

    def add_comanda(self, comanda):
        self.comanda_repo.add(comanda)

    def get_all_comenzi(self):
        return self.comanda_repo.get_all()

    def get_comanda_by_id(self, comanda_id):
        return self.comanda_repo.get_by_id(comanda_id)

    def update_comanda(self, comanda):
        self.comanda_repo.update(comanda)

    def delete_comanda(self, comanda_id):
        self.comanda_repo.delete(comanda_id)

    def creeaza_comanda(self, client_id, produs_id, cantitate=1):
        # 1. Creează o comandă nouă
        comanda = Comanda(client_id=client_id)
        self.comanda_repo.add(comanda)

        # 2. Adaugă detaliu comandă
        detaliu = DetaliiComanda(comanda_id=comanda.id, produs_id=produs_id, cantitate=cantitate)
        self.comanda_repo.session.add(detaliu)

        self.comanda_repo.session.commit()

    def get_by_client(self, client_id):
        return self.comanda_repo.get_by_client(client_id)