import pymongo

# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://nome_utente:passoword@cluster0.j7ux3yl.mongodb.net')

nome_database = "dbInsertOne"
nome_collezione = "utenti"

# Dati da inserire
dati_da_inserire1 = {"nome": "Mario", "cognome": "Neri"}
dati_da_inserire2 = {"mail": "prova@gmail.com", "eta": "30"}


try:
    # Selezione del database
    db = client[nome_database]

    # Selezione della collezione dove inserire i dati
    collezione = db[nome_collezione]

    # Inserimento dei dati
    risultato = collezione.insert_one(dati_da_inserire1)

    # Output del risultato dell'inserimento
    print(f"Inserimento avvenuto con successo. Documento inserito con ID: {risultato.inserted_id}")

    # Inserimento dei dati
    risultato = collezione.insert_one(dati_da_inserire2)

    # Output del risultato dell'inserimento
    print(f"Inserimento avvenuto con successo. Documento inserito con ID: {risultato.inserted_id}")
except Exception as e:
    print("Errore durante l'inserimento:", e)
finally:
    # Chiusura della connessione
    client.close()

