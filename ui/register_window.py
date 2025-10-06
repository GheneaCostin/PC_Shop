import tkinter as tk
from tkinter import messagebox

class RegisterWindow:
    def __init__(self, master, client_service):
        self.master = master
        self.master.title("Înregistrare Client")
        self.client_service = client_service

        tk.Label(master, text="Nume:").grid(row=0, column=0, padx=10, pady=5)
        self.nume_entry = tk.Entry(master)
        self.nume_entry.grid(row=0, column=1)

        tk.Label(master, text="Prenume:").grid(row=1, column=0)
        self.prenume_entry = tk.Entry(master)
        self.prenume_entry.grid(row=1, column=1)

        tk.Label(master, text="Email:").grid(row=2, column=0)
        self.email_entry = tk.Entry(master)
        self.email_entry.grid(row=2, column=1)

        tk.Label(master, text="Parolă:").grid(row=3, column=0)
        self.parola_entry = tk.Entry(master, show="*")
        self.parola_entry.grid(row=3, column=1)

        tk.Button(master, text="Înregistrează", command=self.register).grid(row=4, column=0, columnspan=2, pady=10)

    def register(self):
        nume = self.nume_entry.get()
        prenume = self.prenume_entry.get()
        email = self.email_entry.get()
        parola = self.parola_entry.get()

        if not all([nume, prenume, email, parola]):
            messagebox.showerror("Eroare", "Toate câmpurile sunt obligatorii.")
            return

        try:
            self.client_service.register_client(nume, prenume, email, parola)
            messagebox.showinfo("Succes", "Client înregistrat cu succes.")
            self.master.destroy()
        except ValueError as ve:
            messagebox.showerror("Eroare", str(ve))
