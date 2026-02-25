import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "dbInsertMany"
nome_collezione = "utenti"

# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]

#cercare utenti con età maggiore di 29 anni

# Esegui la query per trovare gli utenti con età maggiore di 29 anni
users_over_29 = collezione.find({'età': {'$gt': 29}})

for elem in users_over_29:
    print(elem)

print("---------------")
# Esegui la query per trovare gli utenti che hanno 25 o 30 anni
ris = collezione.find({'età': {'$in': [25,30]}})

for elem in ris:
    print(elem)

print("-------------")

# Esegui la query per trovare gli utenti con almeno 30 anni ma non di cognome Rossi
users_query = {
    '$and': [
        {'età': {'$gte': 30}},  # Utenti con età maggiore o uguale a 30 anni
        {'cognome': {'$ne': 'Rossi'}}  # Utenti che non hanno cognome Rossi
    ]
}

# Trova gli utenti corrispondenti alla query
users_result = collezione.find(users_query)

# Stampare i risultati della query
for user in users_result:
    print(user)