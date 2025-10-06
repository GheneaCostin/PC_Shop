from sqlalchemy import create_engine
from model.base import Base
from model.produs import Produs
from repository.produs_repository import ProdusRepository
from service.produs_service import ProdusService
from sqlalchemy.orm import sessionmaker




# Creează conexiunea cu baza de date SQLite
engine = create_engine('sqlite:///D:/Apps/PyCharm/PythonProject2/data/magazin_pc.db')

Session = sessionmaker(bind=engine)
session = Session()



Session = sessionmaker(bind=engine)
session = Session()

produs_repo = ProdusRepository(session)
produs_service = ProdusService(produs_repo)

# Creează tabelele dacă nu există
Base.metadata.create_all(engine)

produs_nou = Produs(denumire='Placă Video RTX 4070', pret=3500.0, stoc=5)
produs_service.add_produs(produs_nou)
print(produs_service.get_all_produse())
