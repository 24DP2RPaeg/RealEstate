# Importē galveno izvēlni
from menu import main_menu
# Importē funkciju, kas inicializē (izveido) nepieciešamos failus
from file_manager import init_files


# Pārbauda, vai šis fails tiek palaists kā galvenā programma
if __name__ == "__main__":
    # Inicializē failus (piemēram, izveido tukšus failus, ja tie neeksistē)
    init_files()
    # Palaiž galveno izvēlni
    main_menu()