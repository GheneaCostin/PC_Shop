class DetaliiComandaService:
    def __init__(self, detalii_repo):
        self.detalii_repo = detalii_repo

    def add_detalii(self, detaliu):
        self.detalii_repo.add(detaliu)

    def get_all_detalii(self):
        return self.detalii_repo.get_all()

    def get_detalii_by_id(self, detalii_id):
        return self.detalii_repo.get_by_id(detalii_id)

    def update_detalii(self, detaliu):
        self.detalii_repo.update(detaliu)

    def delete_detalii(self, detalii_id):
        self.detalii_repo.delete(detalii_id)
