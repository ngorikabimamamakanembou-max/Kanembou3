import csv
from datetime import datetime

FICHIER = "inscriptions.csv"


def initialiser_fichier():
    try:
        with open(FICHIER, "x", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Nom",
                "Prénom",
                "Âge",
                "Classe",
                "Téléphone",
                "Date d'inscription"
            ])
    except FileExistsError:
        pass


def inscription():
    print("=" * 45)
    print("  SYSTÈME D’INSCRIPTION - CSP GOURE")
    print("=" * 45)

    nom = input("Nom : ").strip()
    prenom = input("Prénom : ").strip()

    while True:
        try:
            age = int(input("Âge : "))
            if age <= 0:
                print("Âge invalide.")
            else:
                break
        except ValueError:
            print("Veuillez entrer un nombre valide.")

    classe = input("Classe : ").strip()
    telephone = input("Téléphone : ").strip()

    date_inscription = datetime.now().strftime("%d/%m/%Y %H:%M")

    print("\n📋 Récapitulatif")
    print("-" * 30)
    print(f"Nom : {nom}")
    print(f"Prénom : {prenom}")
    print(f"Âge : {age}")
    print(f"Classe : {classe}")
    print(f"Téléphone : {telephone}")

    confirmer = input("\nConfirmer l’inscription ? (oui/non) : ").lower()

    if confirmer == "oui":
        enregistrer(nom, prenom, age, classe, telephone, date_inscription)
        print("\n✅ Inscription enregistrée avec succès !")
    else:
        print("\n❌ Inscription annulée.")


def enregistrer(nom, prenom, age, classe, telephone, date):
    with open(FICHIER, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([nom, prenom, age, classe, telephone, date])


if __name__ == "__main__":
    initialiser_fichier()
    inscription()
