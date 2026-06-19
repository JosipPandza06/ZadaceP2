def obrni_string(s):
    if len(s) == 0:
        return

    obrni_string(s[1:])
    print(s[0], end="")


tekst = input("Unesi string: ")

obrni_string(tekst)
