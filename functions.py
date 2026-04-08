from validation import validate_string, validate_price
from file_manager import save_property, load_properties
from auth import current_user


# Jauna īpašuma pievienošana
def add_property():
    # Pārbauda vai lietotājs ir ielogojies
    if not current_user:
        print("Jāielogojas!")
        return

    print("\n--- Pievienot īpašumu ---")

    # Nosaukums
    name = input("Nosaukums: ")
    if not validate_string(name, "Nosaukums"):
        return

    # Atrašanās vieta
    location = input("Atrašanās vieta: ")
    if not validate_string(location, "Vieta"):
        return

    # Cena
    price = input("Cena: ")
    if not validate_price(price):
        return

    # Ielādē esošos īpašumus
    properties = load_properties()

    # Izveido jaunu ID
    try:
        last_id = int(properties[-1][0])
        new_id = last_id + 1
    except:
        new_id = 1

    # Saglabā īpašumu (ar owner ID)
    save_property([new_id, name, location, price, current_user["id"]])

    print("Īpašums veiksmīgi pievienots!")


# Visu īpašumu apskate
def view_properties():
    print("\n--- Visi īpašumi ---")

    properties = load_properties()

    # Izlaiž header
    for row in properties[1:]:
        print(" | ".join(row))


# Meklēšana
def search_property():
    print("\n--- Meklēt īpašumu ---")

    keyword = input("Ievadi nosaukumu vai vietu: ").lower()

    properties = load_properties()
    found = False

    for row in properties[1:]:
        # Meklē nosaukumā vai vietā
        if keyword in row[1].lower() or keyword in row[2].lower():
            print(" | ".join(row))
            found = True

    if not found:
        print("Nav atrastu rezultātu.")


# Filtrēšana pēc cenas
def filter_by_price():
    print("\n--- Filtrēt pēc cenas ---")

    try:
        max_price = float(input("Ievadi maksimālo cenu: "))
    except:
        print("Nederīga cena!")
        return

    properties = load_properties()
    found = False

    for row in properties[1:]:
        try:
            if float(row[3]) <= max_price:
                print(" | ".join(row))
                found = True
        except:
            continue

    if not found:
        print("Nav īpašumu šajā cenu diapazonā.")