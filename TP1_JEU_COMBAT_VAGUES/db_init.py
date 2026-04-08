from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["jeu_monstreux"]

liste_persos   = db["personnages"]
liste_monstres = db["monstres"]
liste_equipes  = db["equipes"]