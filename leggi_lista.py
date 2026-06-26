with open("lista-spesa.txt", encoding="utf-8-sig") as f:
    cont = 0
    for riga in f:
        cont+=1
        print(f"{cont}. {riga.strip().upper()}")