# data/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from model.base import Base
from model.client import Client
from model.angajat import Angajat
from model.produs import Produs
from model.comanda import Comanda
from model.detalii_comanda import DetaliiComanda

# Calea către baza de date SQLite (o poți schimba dacă vrei altă locație)
DATABASE_URL = "sqlite:///D:/Apps/PyCharm/PythonProject2/data/magazin_pc.db"

# Creăm engine-ul
engine = create_engine(DATABASE_URL, echo=True)

# Creăm tabelele în baza de date dacă nu există deja
Base.metadata.create_all(engine)

# Factory pentru sesiuni
SessionLocal = sessionmaker(bind=engine)

# Functie utila pentru obtinerea unei sesiuni
def get_session():
    return SessionLocal()
