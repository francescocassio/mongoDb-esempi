import pymongo
import json
# Connessione al database MongoDB
client = pymongo.MongoClient('mongodb+srv://cristina:generation@cluster0.o6lbxgk.mongodb.net/')

nome_database = "scuola"
nome_collezione = "studenti"


with open("studenti.json","r", encoding ="UTF-8") as f:
    dati = json.load(f)

try:
    # Selezione del database
    db = client[nome_database]

    # Selezione della collezione dove inserire i dati
    collezione = db[nome_collezione]

    # Inserimento dei dati
    for studente in dati:
        risultato = collezione.insert_one(studente)

        # Output del risultato dell'inserimento
        print(f"Inserimento avvenuto con successo. Documento inserito con ID: {risultato.inserted_id}")

except Exception as e:
    print("Errore durante l'inserimento:", e)
finally:
    # Chiusura della connessione
    client.close()