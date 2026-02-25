import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "dbInsertMany"
nome_collezione = "utenti"

# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]

ris = collezione.update_one({"nome": "Mario"}, {'$set': {"età": 40}})



print("Numero di documenti aggiornati:", ris.modified_count)


#per tutti gli utenti con piu di 29 anni aggiungere un campo over30 True
#
