import re

regex_email = r"^[a-zA-Z]+\.[a-zA-Z]+@fpmoz\.sum\.ba$"

regex_eduid = r"^[a-zA-Z]+\.[a-zA-Z]+\d*@sum\.ba$"


email = input("Unesi email: ")
eduid = input("Unesi eduID: ")


if re.search(regex_email, email):
    print("Email ispravan")
else:
    print("Email NIJE ispravan")

if re.search(regex_eduid, eduid):
    print("eduID ispravan")
else:
    print("eduID NIJE ispravan")
