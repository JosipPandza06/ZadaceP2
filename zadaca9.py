def pozdrav(ime):
    return f"Pozdrav {ime}!"

dobrodoslica = lambda ime: f"Dobrodošao {ime}!"

def ispisi_funkciju(funkcija, ime):
    print(funkcija(ime))

ime = input("Unesi ime: ")

ispisi_funkciju(pozdrav, ime)
ispisi_funkciju(dobrodoslica, ime)
