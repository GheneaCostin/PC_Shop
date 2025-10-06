from model.client import Client
from repository.client_repository import ClientRepository
from service.client_service import ClientService
from sqlalchemy.orm import sessionmaker
from data import database  # ai nevoie de un engine SQLAlchemy

Session = sessionmaker(bind=engine)
session = Session()

client_repo = ClientRepository(session)
client_service = ClientService(client_repo)

# Test adăugare
client_nou = Client(nume='Popescu', prenume='Ion', email='ion.popescu@example.com', parola='test123')
client_service.add_client(client_nou)

# Test listare
clienti = client_service.get_all_clients()
print("Toți clienții:", clienti)

# Test căutare
client_gasit = client_service.get_client_by_id(client_nou.id)
print("Client găsit:", client_gasit)

# Test update
client_gasit.nume = 'Ionescu'
client_service.update_client(client_gasit)
print("Client actualizat:", client_service.get_client_by_id(client_gasit.id))

# Test ștergere
client_service.delete_client(client_gasit.id)
print("Clienți după ștergere:", client_service.get_all_clients())
