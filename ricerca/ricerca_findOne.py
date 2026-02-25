import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "dbInsertMany"
nome_collezione = "utenti"

# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]

ris = collezione.find_one({'cognome': "Rossi"})

print(ris)

#https://www.mongodb.com/docs/manual/reference/operator/query/
#https://www.w3schools.com/mongodb/mongodb_query_operators.php

