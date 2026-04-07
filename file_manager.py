import csv, os

PROP_FILE = "ipasumi.csv"
USER_FILE = "users.csv"


def init_files():
    if not os.path.exists(PROP_FILE):
        with open(PROP_FILE, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(["ID","Nosaukums","Vieta","Cena"])

    if not os.path.exists(USER_FILE):
        with open(USER_FILE, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(["ID","Lietotajs","Parole"])


def save_property(data):
    with open(PROP_FILE, 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow(data)


def load_properties():
    with open(PROP_FILE, 'r', encoding='utf-8') as f:
        return list(csv.reader(f))