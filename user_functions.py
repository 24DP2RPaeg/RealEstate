# Funkcija, kas attēlo lietotāju izvēlni
def user_menu():
    # Bezgalīgs cikls, lai izvēlne atkārtotos līdz lietotājs iziet
    while True:
        # Izvada izvēlnes opcijas
        print("""
--- LIETOTĀJI ---
1. Reģistrēties
2. Autorizēties
3. Rediģēt profilu
4. Mainīt paroli
5. Atpakaļ
""")

        # Lietotājs ievada savu izvēli
        choice = input("Izvēlies: ")

        # Ja izvēle ir '1', simulē reģistrāciju
        if choice == '1':
            print("Reģistrācija (demo)")
        # Ja izvēle ir '2', simulē autorizāciju (ielogošanos)
        elif choice == '2':
            print("Autorizācija (demo)")
        # Ja izvēle ir '3', simulē profila rediģēšanu
        elif choice == '3':
            print("Profila rediģēšana (demo)")
        # Ja izvēle ir '4', simulē paroles maiņu
        elif choice == '4':
            print("Paroles maiņa (demo)")
        # Ja izvēle ir '5', iziet no izvēlnes
        elif choice == '5':
            break