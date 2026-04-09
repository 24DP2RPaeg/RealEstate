from file_manager import load_users, save_user

# Globālais mainīgais, kas glabā pašreizējo lietotāju
current_user = None


# Funkcija lietotāja autorizācijai (login)
def login():
    global current_user

    # Lietotājs ievada datus
    username = input("Lietotājvārds: ")
    password = input("Parole: ")

    # Ielādē visus lietotājus no faila
    users = load_users()

    # Izlaiž header rindu un pārbauda katru lietotāju
    for row in users[1:]:
        # Pārbauda lietotājvārdu un paroli
        if row[1] == username and row[2] == password:

            # Pārbauda vai lietotājs nav bloķēts
            if len(row) > 3 and row[3] == "blocked":
                print("Lietotājs ir bloķēts!")
                return

            # Saglabā pašreizējo lietotāju (session)
            current_user = {
                "id": row[0],
                "username": row[1],
                "role": "admin" if row[1] == "admin" else "user"
            }

            print(f"Welcome {username}!")
            return

    # Ja dati neatbilst
    print("Nepareizi dati!")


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

    # Saglabā jauno lietotāju failā
    save_user([new_id, username, password, "active"])

    print("Reģistrācija veiksmīga!")


# Funkcija atteikšanai no sistēmas (logout)
def logout():
    global current_user
    current_user = None
    print("Izlogojies!")