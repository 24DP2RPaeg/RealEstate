# Importē funkciju, kas ielādē īpašumus no faila
from file_manager import load_properties


# Funkcija, kas attēlo meklēšanas izvēlni
def search_menu():
    # Bezgalīgs cikls, lai izvēlne atkārtotos līdz lietotājs iziet
    while True:
        # Izvada izvēlnes opcijas
        print("""
--- MEKLĒŠANA ---
1. Meklēt
2. Filtrēt pēc cenas
3. Atpakaļ
""")

        # Lietotājs ievada savu izvēli
        choice = input("Izvēlies: ")

        # Izsauc meklēšanas funkciju
        if choice == '1':
            search()
        # Izsauc filtrēšanas pēc cenas funkciju
        elif choice == '2':
            filter_price()
        # Iziet no izvēlnes
        elif choice == '3':
            break


# Funkcija meklēšanai pēc atslēgvārda
def search():
    keyword = input("Meklēt: ").lower()
    
    for row in load_properties()[1:]:

        # pārbauda vai rinda ir derīga
        if not row or len(row) < 3:
            continue

        try:
            if keyword in row[1].lower() or keyword in row[2].lower():
                print(" | ".join(row))
        except:
            continue


# Funkcija filtrēšanai pēc cenas
def filter_price():
    print("\n--- Filtrēt pēc cenas ---")

    try:
        max_price = float(input("Ievadi maksimālo cenu: "))
    except:
        print("Nederīga cena!")
        return

    properties = load_properties()
    found = False

    # izlaiž header
    for row in properties[1:]:

        # pārbauda, vai rindai pietiek kolonnu
        if not row or len(row) < 4:
            continue

        try:
            if float(row[3]) <= max_price:
                print(" | ".join(row))
                found = True
        except:
            continue

    if not found:
        print("Nav īpašumu šajā cenu diapazonā.")