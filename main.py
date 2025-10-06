from userService import UserService

class UserController:
    def __init__(self):
        self.service = UserService()

    def login(self):
        username = input("Introdu username: ")
        password = input("Introdu parola: ")
        if self.service.login(username, password):
            print("✅ Autentificare reusita!")
        else:
            print("❌ Username sau parola gresita!")

    def register(self):
        username = input("Alege username: ")
        password = input("Alege parola: ")
        success = self.service.register(username, password)
        if success:
            print("✅ Cont creat cu succes!")
        else:
            print("❌ Username-ul este deja folosit!")

def run():
    controller = UserController()

    while True:
        print("\n=== Meniu Principal ===")
        print("1. Login")
        print("2. Inregistrare")
        print("3. Iesire")

        opt = input("Alege optiunea: ")

        if opt == "1":
            controller.login()
        elif opt == "2":
            controller.register()
        elif opt == "3":
            print("La revedere!")
            break
        else:
            print("❗ Optiune invalida!")

if __name__ == "__main__":
    run()
