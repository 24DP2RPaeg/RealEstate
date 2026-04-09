from file_manager import load_users, save_user
# Funkcija jauna lietotāja reģistrēšanai
def register():
    # Lietotājs ievada jaunos datus
    username = input("Ievadi jaunu lietotājvārdu: ")
    password = input("Ievadi jaunu paroli: ")

    # Pārbauda vai lauki nav tukši
    if username == "" or password == "":
        print("Visi lauki ir obligāti!")
        return

    # Ielādē visus lietotājus no faila
    users = load_users()

    # Izlaiž header rindu un pārbauda vai lietotājvārds jau neeksistē
    for row in users[1:]:
        if row[1] == username:
            print("Šāds lietotājs jau eksistē!")
            return

    # Izveido jaunu ID
    new_id = str(len(users))

    # Pievieno jauno lietotāju sarakstam
    users.append([new_id, username, password, "active"])

    # Saglabā atjaunotos lietotājus failā
    save_user(users)

    print("Reģistrācija veiksmīga!")