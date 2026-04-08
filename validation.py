# Pārbauda vai teksts nav tukšs
def validate_string(v, name):
    if not v.strip():
        print(f"Kļūda: lauks '{name}' nedrīkst būt tukšs")
        return False
    return True


# Pārbauda vai cena ir derīgs skaitlis
def validate_price(v):
    try:
        price = float(v)

        # Cena jābūt pozitīvai
        if price <= 0:
            print("Kļūda: cenai jābūt lielākai par 0")
            return False

        return True

    except ValueError:
        print("Kļūda: cena jāievada kā skaitlis")
        return False