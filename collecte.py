import os
import time
import requests

url = "https://portail-api-data.montpellier.fr/ngsi-ld/v1/entities?type=OffStreetParking&limit=1000"
nom_fichier = "historique_parkings.csv"

fichier_existe = os.path.isfile(nom_fichier)

response = requests.get(url, timeout=15)
response.raise_for_status()
data = response.json()
timestamp = int(time.time())

with open(nom_fichier, "a", encoding="utf-8") as f:
    if not fichier_existe:
        f.write("timestamp;nom_parking;places_libres;places_totales\n")

    for parking in data:
        if "status" in parking and parking["status"]["value"] == "Open":
            if (
                "name" in parking
                and "availableSpotNumber" in parking
                and "totalSpotNumber" in parking
            ):
                nom = parking["name"]["value"]
                libres = parking["availableSpotNumber"]["value"]
                totales = parking["totalSpotNumber"]["value"]
                f.write(f"{timestamp};{nom};{libres};{totales}\n")

print("Relevé enregistré dans", nom_fichier)
