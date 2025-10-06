class AngajatService:
    def __init__(self, angajat_repo):
        self.angajat_repo = angajat_repo

    def add_angajat(self, angajat):
        self.angajat_repo.add(angajat)

    def get_all_angajati(self):
        return self.angajat_repo.get_all()

    def get_angajat_by_id(self, angajat_id):
        return self.angajat_repo.get_by_id(angajat_id)

    def update_angajat(self, angajat):
        self.angajat_repo.update(angajat)

    def delete_angajat(self, angajat_id):
        self.angajat_repo.delete(angajat_id)

    def login(self, email, parola):
        angajat = self.angajat_repo.get_by_email(email)
        if angajat and angajat.parola == parola:
            return angajat
        return None