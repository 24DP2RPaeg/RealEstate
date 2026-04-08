from auth import login, logout, current_user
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
2. Lietotāji / Sludinājumi
3. Meklēšana
4. Admin
5. Logout
6. Iziet
""")

        choice = input("Izvēlies: ")

        # Pieteikšanās
        if choice == '1':
            login()

        # Lietotāju funkcijas
        elif choice == '2':
            if current_user:
                property_menu()
            else:
                print("Jāielogojas!")

        # Meklēšana pieejama visiem
        elif choice == '3':
            search_menu()

        # Admin funkcijas
        elif choice == '4':
            if current_user and current_user["role"] == "admin":
                admin_menu()
            else:
                print("Nav admin piekļuves!")

        # Logout
        elif choice == '5':
            logout()

        # Iziet no programmas
        elif choice == '6':
            break

        else:
            print("Kļūda!")