from sqlalchemy import create_engine

from model.angajat import Angajat  # importă modelul
from model.base import Base
from service.angajat_service import AngajatService  # asigură-te că ai serviciul
from repository.angajat_repository import AngajatRepository
from sqlalchemy.orm import Session, sessionmaker

engine = create_engine('sqlite:///D:/Apps/PyCharm/PythonProject2/data/magazin_pc.db')
Session = sessionmaker(bind=engine)
session = Session()
Base.metadata.create_all(engine)


repo = AngajatRepository(session)
service = AngajatService(repo)


angajat1 = Angajat(nume="Ionescu", prenume="Maria", email="maria.ionescu@magazinpc.ro", parola="parola1")
angajat2 = Angajat(nume="Popa", prenume="Andrei", email="andrei.popa@magazinpc.ro", parola="parola2")


service.add_angajat(angajat1)
service.add_angajat(angajat2)

print("Cei 2 angajați au fost adăugați.")
