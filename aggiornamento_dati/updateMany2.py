import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "nuovoDb"
nome_collezione = "utenti"

# # Dati da inserire
# dati_da_inserire = [
#     {"nome": "Mario", "cognome": "Rossi", "età": 30, "città": "Milano"},
#     {"nome": "Paolo", "cognome": "Verdi", "età": 25, "città": "Torino"},
#     {"nome": "Luigi", "cognome": "Bianchi", "età": 35, "città": "Milano"}
# ]
#
# try:
#     # Selezione del database
#     db = client[nome_database]
#
#     # Selezione della collezione dove inserire i dati
#     collezione = db[nome_collezione]
#
#     # Inserimento dei dati
#     risultato = collezione.insert_many(dati_da_inserire)
#
#     # Output del risultato dell'inserimento
#     print(f"Inserimento avvenuto con successo. Documento inserito con ID: {risultato.inserted_ids}")
# except Exception as e:
#     print("Errore durante l'inserimento:", e)
# finally:
#     # Chiusura della connessione
#     client.close()


#
# Selezione del database
db = client[nome_database]

# Selezione della collezione dove cercare i dati
collezione = db[nome_collezione]

ris = collezione.update_many({"città": "Milano"}, {'$set': {"cap": "34500"}})

# Stampare il numero di documenti aggiornati
print("Numero di documenti aggiornati:", ris.modified_count)
