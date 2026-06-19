import re

regex = r"^J(?=.*[0-5])(?=.*\s).*P$"

tekst = input("Unesi string: ")

if re.search(regex, tekst):
    print("Podudaranje")
else:
    print("Nema podudaranja")
