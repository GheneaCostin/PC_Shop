from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from model.base import Base
from model.client import Client
from repository.client_repository import ClientRepository

# Creează conexiunea cu baza de date SQLite
engine = create_engine('sqlite:///D:/Apps/PyCharm/PythonProject2/data/magazin_pc.db')

Session = sessionmaker(bind=engine)
session = Session()

# Creează tabelele dacă nu există
Base.metadata.create_all(engine)

# Inițializează repository-ul
client_repo = ClientRepository(session)

# 1. Adaugă un client nou
client_nou = Client(nume='Popescu', prenume='Ion', email='popescu.ion@example.com', parola='parola123')
client_repo.add(client_nou)
print("Client adaugat.")

# 2. Afișează toți clienții
print("Lista clientilor:")
for client in client_repo.get_all():
    print(f"{client.id}: {client.nume} {client.prenume} - {client.email}")

# 3. Modifică clientul
client_modificat = client_repo.get_by_id(client_nou.id)
client_modificat.nume = 'Ionescu'
client_repo.update(client_modificat)
print(f"Client actualizat: {client_modificat.nume}")

# 4. Șterge clientul
client_repo.delete(client_modificat.id)
print("Client sters.")
