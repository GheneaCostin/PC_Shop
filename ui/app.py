import tkinter as tk

from repository.comanda_repository import ComandaRepository
from repository.produs_repository import ProdusRepository
from service.comanda_service import ComandaService
from service.produs_service import ProdusService
from ui.login_window import LoginWindow
from ui.client_menu import ClientMenu

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from model.base import Base
from repository.client_repository import ClientRepository
from repository.angajat_repository import AngajatRepository
from service.client_service import ClientService
from service.angajat_service import AngajatService
from ui.angajat_menu import AngajatMenu


def open_client_menu(client):
    print(f"Client logat: {client.nume}")  # înlocuiește ulterior cu UI real
    client_window = tk.Toplevel()  # se deschide o nouă fereastră
    ClientMenu(client_window, client, produs_service, comanda_service)

def open_angajat_menu(angajat):
    angajat_window = tk.Toplevel()
    AngajatMenu(angajat_window, angajat, produs_service)

if __name__ == "__main__":
    engine = create_engine('sqlite:///D:/Apps/PyCharm/PythonProject2/data/magazin_pc.db')
    Session = sessionmaker(bind=engine)
    session = Session()

    client_repo = ClientRepository(session)
    angajat_repo = AngajatRepository(session)
    produs_repo = ProdusRepository(session)
    comanda_repo = ComandaRepository(session)

    comanda_service = ComandaService(comanda_repo)
    produs_service = ProdusService(produs_repo)
    client_service = ClientService(client_repo)
    angajat_service = AngajatService(angajat_repo)

    root = tk.Tk()
    LoginWindow(
        root,
        client_service,
        angajat_service,
        produs_service,
        comanda_service,
        open_client_menu,
        open_angajat_menu)
    root.mainloop()
