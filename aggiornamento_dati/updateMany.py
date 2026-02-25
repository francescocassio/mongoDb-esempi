import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "dbInsertMany"
nome_collezione = "utenti"

# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]

ris = collezione.update_one({"nome": "Mario"}, {'$set': {"nuova": True}})

print(ris)

# Esegui l'aggiornamento per i nomi degli utenti che iniziano con "m"
update_query = {
    'nome': {'$regex': '^M'}
}

# Nuovo valore per il campo "name"
new_name = "Nuovo Nome"

# Esegui l'aggiornamento
update_result = collezione.update_many(update_query, {'$set': {'nuovo campo': new_name}})

# Stampare il numero di documenti aggiornati
print("Numero di documenti aggiornati:", update_result.modified_count)