import json
import os

taches = []
if os.path.exists("taches.json"):
    with open("taches.json", encoding="utf-8") as f:
        taches = json.load(f)

def ajouter():
    titre = input("Nouvelle tâche : ")
    taches.append({"titre": titre, "faite": False})

def afficher():
    for i, t in enumerate(taches, 1):
        etat = "x" if t["faite"] else " "
        print(f"{i}. [{etat}] {t['titre']}")

def supprimer():
    afficher()
    n = input("Numéro à supprimer : ")
    if n.isdigit() and 1 <= int(n) <= len(taches):
        taches.pop(int(n) - 1)

def terminer():
    afficher()
    n = input("Numéro terminé : ")
    if n.isdigit() and 1 <= int(n) <= len(taches):
        taches[int(n) - 1]["faite"] = True

while True:
    choix = input("\n1.Ajouter 2.Afficher 3.Supprimer 4.Terminer 0.Quitter : ")
    if choix == "1":
        ajouter()
    elif choix == "2":
        afficher()
    elif choix == "3":
        supprimer()
    elif choix == "4":
        terminer()
    elif choix == "0":
        with open("taches.json", "w", encoding="utf-8") as f:
            json.dump(taches, f)
        break