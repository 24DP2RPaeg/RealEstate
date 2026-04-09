import auth
from user_functions import user_menu
from property_functions import property_menu
from search_functions import search_menu
from admin_functions import admin_menu


# Galvenā izvēlne
def main_menu():
    while True:
        print("""
===== SISTĒMA =====
1. Login
2. Reģistrēties
3. Lietotāji / Sludinājumi
4. Meklēšana
5. Admin
6. Logout
7. Iziet
""")

        choice = input("Izvēlies: ")

        # Pieteikšanās
        if choice == '1':
            auth.login()

        # Reģistrēšanās
        elif choice == '2':
            auth.register()

        # Lietotāju funkcijas
        elif choice == '3':
            if auth.current_user:
                property_menu()
            else:
                print("Jāielogojas!")

        # Meklēšana pieejama visiem
        elif choice == '4':
            search_menu()

        # Admin funkcijas
        elif choice == '5':
            if auth.current_user and auth.current_user["role"] == "admin":
                admin_menu()
            else:
                print("Nav admin piekļuves!")

        # Logout
        elif choice == '6':
            auth.logout()

        # Iziet no programmas
        elif choice == '7':
            break

        else:
            print("Kļūda!")