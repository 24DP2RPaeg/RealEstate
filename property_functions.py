# Importē funkcijas darbam ar failiem (saglabāšana un ielāde)
from file_manager import save_property, load_properties
# Importē validācijas funkcijas
from validation import validate_string, validate_price


# Funkcija, kas attēlo sludinājumu (īpašumu) izvēlni
def property_menu():
    # Bezgalīgs cikls, lai izvēlne darbotos līdz lietotājs iziet
    while True:
        # Izvada izvēlnes opcijas
        print("""
--- SLUDINĀJUMI ---
1. Izveidot
2. Apskatīt
3. Dzēst
4. Atpakaļ
""")

        # Lietotājs ievada savu izvēli
        choice = input("Izvēlies: ")

        # Ja izvēle ir '1', izsauc īpašuma pievienošanas funkciju
        if choice == '1':
            add_property()
        # Ja izvēle ir '2', izsauc īpašumu apskates funkciju
        elif choice == '2':
            view_properties()
        # Ja izvēle ir '3', izsauc dzēšanas funkciju
        elif choice == '3':
            delete_property()
        # Ja izvēle ir '4', iziet no izvēlnes
        elif choice == '4':
            break


# Funkcija jauna īpašuma pievienošanai
def add_property():
    # Lietotājs ievada nosaukumu
    name = input("Nosaukums: ")
    # Pārbauda, vai tas nav tukšs
    if not validate_string(name, "Nosaukums"):
        return

    # Lietotājs ievada atrašanās vietu
    location = input("Vieta: ")
    # Pārbauda, vai tā nav tukša
    if not validate_string(location, "Vieta"):
        return

    # Lietotājs ievada cenu
    price = input("Cena: ")
    # Pārbauda, vai cena ir derīga
    if not validate_price(price):
        return

    # Ielādē visus īpašumus
    props = load_properties()
    # Izveido jaunu ID (balstoties uz ierakstu skaitu)
    new_id = len(props)
    # Saglabā jauno īpašumu
    save_property([new_id, name, location, price])


# Funkcija visu īpašumu attēlošanai
def view_properties():
    properties = load_properties()

    for row in properties[1:]:
        if not row or len(row) < 4:
            continue
        print(" | ".join(row))


# Funkcija īpašuma dzēšanai (šobrīd tikai demo)
def delete_property():
    # Pagaidām tikai izvada ziņojumu
    print("Dzēšana (vienkāršota demo)")