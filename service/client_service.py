class ClientService:
    def __init__(self, client_repo):
        self.client_repo = client_repo

    def add_client(self, client):
        self.client_repo.add(client)

    def get_all_clients(self):
        return self.client_repo.get_all()

    def get_client_by_id(self, client_id):
        return self.client_repo.get_by_id(client_id)

    def update_client(self, client):
        self.client_repo.update(client)

    def delete_client(self, client_id):
        self.client_repo.delete(client_id)

    def login(self, email, parola):
        client = self.client_repo.get_by_email(email)
        if client and client.parola == parola:
            return client
        return None

    def register_client(self, nume, prenume, email, parola):
        if self.client_repo.get_by_email(email):
            raise ValueError("Există deja un client cu acest email.")
        from model.client import Client
        client_nou = Client(nume=nume, prenume=prenume, email=email, parola=parola)
        self.client_repo.add(client_nou)