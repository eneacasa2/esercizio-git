with open("lista-spesa.txt", encoding="utf-8-sig") as f:
    for riga in f:
        print(riga.strip())