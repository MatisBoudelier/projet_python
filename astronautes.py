# Matis BOUDELIER

import requests

contenu = requests.get("http://api.open-notify.org/astros.json?craft=ISS")
for personne in contenu.json()["people"]:
    print(personne)

