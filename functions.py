# Importē validācijas funkcijas no cita faila
from validation import validate_string, validate_price
# Importē funkcijas darbam ar failiem (saglabāšana un ielāde)
from file_manager import save_property, load_properties


# Funkcija jauna īpašuma pievienošanai
def add_property():
    print("\n--- Pievienot īpašumu ---")

    # Lietotājs ievada īpašuma nosaukumu
    name = input("Nosaukums: ")
    # Pārbauda, vai nosaukums nav tukšs
    if not validate_string(name, "Nosaukums"):
        return  # Ja nav derīgs, funkcija beidzas

    # Lietotājs ievada atrašanās vietu
    location = input("Atrašanās vieta: ")
    # Pārbauda, vai atrašanās vieta nav tukša
    if not validate_string(location, "Atrašanās vieta"):
        return

    # Lietotājs ievada cenu
    price = input("Cena: ")
    # Pārbauda, vai cena ir derīgs pozitīvs skaitlis
    if not validate_price(price):
        return

    # Ielādē visus esošos īpašumus no faila
    properties = load_properties()
    # Izveido jaunu ID (balstoties uz ierakstu skaitu)
    new_id = len(properties)

    # Saglabā jauno īpašumu (kā sarakstu)
    save_property([new_id, name, location, price])
    print("Īpašums veiksmīgi pievienots!")


# Funkcija visu īpašumu attēlošanai
def view_properties():
    print("\n--- Visi īpašumi ---")
    # Ielādē visus īpašumus
    properties = load_properties()

    # Izvada katru ierakstu
    for row in properties:
        # Savieno saraksta elementus vienā rindā ar " | "
        print(" | ".join(row))


# Funkcija īpašuma meklēšanai pēc atslēgvārda
def search_property():
    print("\n--- Meklēt īpašumu ---")
    # Lietotājs ievada meklējamo tekstu (pārvērš uz mazajiem burtiem)
    keyword = input("Ievadi nosaukumu vai vietu: ").lower()

    # Ielādē visus īpašumus
    properties = load_properties()

    # Iterē cauri visiem ierakstiem (izlaiž pirmo rindu, ja tā ir virsraksts)
    for row in properties[1:]:
        # Pārbauda, vai atslēgvārds ir nosaukumā vai atrašanās vietā
        if keyword in row[1].lower() or keyword in row[2].lower():
            # Ja atbilst, izvada ierakstu
            print(" | ".join(row))