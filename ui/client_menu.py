import tkinter as tk
from tkinter import messagebox

class ClientMenu:
    def __init__(self, master, client, produs_service, comanda_service):
        self.master = master
        self.master.title(f"Client: {client.nume} {client.prenume}")
        self.client = client
        self.produs_service = produs_service
        self.comanda_service = comanda_service

        # Butoane principale
        tk.Button(master, text="Vezi Produse", command=self.vezi_produse).grid(row=0, column=0, pady=5, padx=5)
        tk.Button(master, text="Cumpără Produs", command=self.cumpara_produs).grid(row=0, column=1, pady=5, padx=5)
        tk.Button(master, text="Vezi Comenzile Mele", command=self.vezi_comenzi).grid(row=1, column=0, pady=5, padx=5)
        tk.Button(master, text="Logout", command=master.destroy).grid(row=1, column=1, pady=5, padx=5)

    def vezi_produse(self):
        produse = self.produs_service.get_all_produse()
        msg = "\n".join([f"{p.id} - {p.denumire} ({p.pret} lei)" for p in produse])
        messagebox.showinfo("Produse Disponibile", msg or "Niciun produs disponibil.")

    def cumpara_produs(self):
        def trimite_comanda():
            try:
                produs_id = int(entry_id.get())
                cantitate = int(entry_cantitate.get())
                self.comanda_service.creeaza_comanda(self.client.id, produs_id, cantitate)
                messagebox.showinfo("Succes", "Comanda a fost înregistrată!")
                top.destroy()
            except Exception as e:
                messagebox.showerror("Eroare", f"Comandă eșuată: {e}")

        top = tk.Toplevel(self.master)
        top.title("Cumpără Produs")

        tk.Label(top, text="ID produs:").pack(pady=5)
        entry_id = tk.Entry(top)
        entry_id.pack(pady=5)

        tk.Label(top, text="Cantitate:").pack(pady=5)
        entry_cantitate = tk.Entry(top)
        entry_cantitate.insert(0, "1")
        entry_cantitate.pack(pady=5)

        tk.Button(top, text="Trimite Comanda", command=trimite_comanda).pack(pady=10)


    def vezi_comenzi(self):
        comenzi = self.comanda_service.get_by_client(self.client.id)
        if not comenzi:
            messagebox.showinfo("Comenzile Mele", "Nu ai comenzi plasate.")
            return

        lines = []
        for comanda in comenzi:
            for detaliu in comanda.detalii:
                produs = self.produs_service.get_by_id(detaliu.produs_id)
                lines.append(f"Comanda #{comanda.id}: {produs.denumire} - {produs.pret} lei x {detaliu.cantitate}")

        messagebox.showinfo("Comenzile Mele", "\n".join(lines))
