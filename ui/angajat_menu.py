import tkinter as tk
from tkinter import messagebox

class AngajatMenu:
    def __init__(self, master, angajat, produs_service):
        self.master = master
        self.master.title(f"Angajat: {angajat.nume} {angajat.prenume}")
        self.angajat = angajat
        self.produs_service = produs_service

        # Buton pentru adăugare produs
        tk.Button(master, text="Adaugă Produs", command=self.adauga_produs).pack(pady=10)
        tk.Button(master, text="Logout", command=master.destroy).pack(pady=10)

    def adauga_produs(self):
        top = tk.Toplevel(self.master)
        top.title("Adaugă Produs")

        tk.Label(top, text="Nume:").pack()
        entry_nume = tk.Entry(top)
        entry_nume.pack()

        tk.Label(top, text="Preț:").pack()
        entry_pret = tk.Entry(top)
        entry_pret.pack()

        def salveaza():
            try:
                nume = entry_nume.get()
                pret = float(entry_pret.get())
                if not nume:
                    raise ValueError("Numele nu poate fi gol.")
                self.produs_service.adauga_produs(nume, pret)
                messagebox.showinfo("Succes", "Produs adăugat cu succes!")
                top.destroy()
            except Exception as e:
                messagebox.showerror("Eroare", f"Nu s-a putut adăuga produsul: {e}")

        tk.Button(top, text="Salvează", command=salveaza).pack(pady=10)
