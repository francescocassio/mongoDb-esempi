import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "nuovoDb"
nome_collezione = "utenti"

# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]

for elem in collezione.find():
    print(elem)

print("----------------")

collezione.delete_many({"età": {"$gt": 25}})

for elem in collezione.find():
    print(elem)

