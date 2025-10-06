import tkinter as tk
from tkinter import messagebox
from ui.register_window import RegisterWindow
from ui.client_menu import ClientMenu  # la începutul fișierului

class LoginWindow:
    def __init__(self, master, client_service, angajat_service, produs_service, comanda_service, open_client_menu,open_angajat_menu):
        self.master = master
        self.master.title("Autentificare Magazin PC")
        self.master.geometry("300x200")  # am crescut puțin înălțimea


        self.client_service = client_service
        self.angajat_service = angajat_service
        self.produs_service = produs_service
        self.comanda_service = comanda_service
        self.open_client_menu = open_client_menu
        self.open_angajat_menu = open_angajat_menu


        tk.Label(master, text="Email:").grid(row=0, column=0, padx=10, pady=5)
        self.email_entry = tk.Entry(master)
        self.email_entry.grid(row=0, column=1, pady=5)

        tk.Label(master, text="Parolă:").grid(row=1, column=0, padx=10, pady=5)
        self.parola_entry = tk.Entry(master, show="*")
        self.parola_entry.grid(row=1, column=1, pady=5)

        tk.Button(master, text="Login Client", command=self.login_client).grid(row=2, column=0, pady=10)
        tk.Button(master, text="Login Angajat", command=self.login_angajat).grid(row=2, column=1)

        # ✅ Butonul de register se pune aici în __init__:
        tk.Button(master, text="Register Client", command=self.open_register_window).grid(row=3, column=0, columnspan=2)

    def login_client(self):
        email = self.email_entry.get()
        parola = self.parola_entry.get()
        client = self.client_service.login(email, parola)
        if client:
            messagebox.showinfo("Succes", f"Bine ai venit, {client.nume}!")
            self.master.destroy()
            self.open_client_menu(client)
        else:
            messagebox.showerror("Eroare", "Autentificare client eșuată.")

    def login_angajat(self):
        email = self.email_entry.get()
        parola = self.parola_entry.get()
        angajat = self.angajat_service.login(email, parola)
        if angajat:
            messagebox.showinfo("Succes", f"Bine ai venit, {angajat.nume}!")
            self.master.destroy()
            self.open_angajat_menu(angajat)
        else:
            messagebox.showerror("Eroare", "Autentificare angajat eșuată.")

    def open_register_window(self):
        register_window = tk.Toplevel(self.master)
        RegisterWindow(register_window, self.client_service)

    def open_client_menu(self, client):
        client_window = tk.Tk()
        ClientMenu(client_window, client, self.produs_service, self.comanda_service)
        client_window.mainloop()