from model.produs import Produs


class ProdusService:
    def __init__(self, produs_repo):
        self.produs_repo = produs_repo

    def add_produs(self, produs):
        self.produs_repo.add(produs)

    def adauga_produs(self, nume, pret):
        produs = Produs(denumire=nume, pret=pret)
        self.produs_repo.adauga(produs)

    def get_all_produse(self):
        return self.produs_repo.get_all()

    def get_produs_by_id(self, produs_id):
        return self.produs_repo.get_by_id(produs_id)

    def update_produs(self, produs):
        self.produs_repo.update(produs)

    def delete_produs(self, produs_id):
        self.produs_repo.delete(produs_id)
    def get_by_id(self, produs_id):
        return self.produs_repo.get_by_id(produs_id)