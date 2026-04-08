import csv
import os

# Failu nosaukumi
PROP_FILE = "ipasumi.csv"
USER_FILE = "users.csv"


# Inicializē failus
def init_files():
    # Ja īpašumu fails neeksistē
    if not os.path.exists(PROP_FILE):
        with open(PROP_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Nosaukums", "Vieta", "Cena", "UserID"])

    # Ja lietotāju fails neeksistē
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Lietotajs", "Parole", "Status"])


# Saglabā īpašumu
def save_property(data):
    with open(PROP_FILE, 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow(data)


# Ielādē īpašumus
def load_properties():
    with open(PROP_FILE, 'r', encoding='utf-8') as f:
        return list(csv.reader(f))


# Saglabā lietotāju
def save_user(data):
    with open(USER_FILE, 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow(data)


# Ielādē lietotājus
def load_users():
    with open(USER_FILE, 'r', encoding='utf-8') as f:
        return list(csv.reader(f))