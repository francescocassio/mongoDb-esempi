import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "nuovoDb"
nome_collezione = "utenti"

# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]


#incrementare l'età di ogni utente di 1

#filtro {} vuoto indica tutti i documenti
ris = collezione.update_many({}, {"$inc": {"età": 1}})

# Stampare il numero di documenti aggiornati
print("Numero di documenti aggiornati:", ris.modified_count)

for elem in collezione.find():
    print(elem)

# #filtro {} vuoto indica tutti i documenti
# ris = collezione.update_many({}, {"$set": {"nuova_colonna": "test"}})
#
# # Stampare il numero di documenti aggiornati
# print("Numero di documenti aggiornati:", ris.modified_count)
#
# for elem in collezione.find():
#     print(elem)