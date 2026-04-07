# Importē izvēlnes funkcijas no citiem moduļiem
from user_functions import user_menu
from property_functions import property_menu
from search_functions import search_menu
from admin_functions import admin_menu


# Galvenā sistēmas izvēlne
def main_menu():
    # Bezgalīgs cikls, lai programma darbotos līdz lietotājs iziet
    while True:
        # Izvada galvenās izvēlnes opcijas
        print("""
===== SISTĒMA =====
1. Lietotāji
2. Sludinājumi
3. Meklēšana
4. Administrācija
5. Iziet
""")

        # Lietotājs ievada savu izvēli
        choice = input("Izvēlies: ")

        # Atver lietotāju izvēlni
        if choice == '1':
            user_menu()
        # Atver sludinājumu (īpašumu) izvēlni
        elif choice == '2':
            property_menu()
        # Atver meklēšanas izvēlni
        elif choice == '3':
            search_menu()
        # Atver administratora izvēlni
        elif choice == '4':
            admin_menu()
        # Iziet no programmas
        elif choice == '5':
            break
        # Ja ievade nav pareiza, izvada kļūdas ziņojumu
        else:
            print("Kļūda!")