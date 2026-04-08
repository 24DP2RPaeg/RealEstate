# Funkcija, kas attēlo administratora izvēlni
def admin_menu():
    # Bezgalīgs cikls, lai izvēlne darbotos līdz lietotājs iziet
    while True:
        # Izdrukā izvēlnes opcijas
        print("""
--- ADMIN ---
1. Pārvaldīt lietotājus
2. Dzēst lietotāju
3. Atpakaļ
""")

        # Lietotājs ievada savu izvēli 
        choice = input("Izvēlies: ")

        # Ja izvēle ir '1', izvada lietotāju pārvaldības ziņojumu
        if choice == '1':
            print("User management (demo)")
        # Ja izvēle ir '2', izvada lietotāja dzēšanas ziņojumu
        elif choice == '2':
            print("Delete user (demo)")
        # Ja izvēle ir '3', iziet no cikla (atgriežas atpakaļ)
        elif choice == '3':
            break