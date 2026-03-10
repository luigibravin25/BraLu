# 1. Imposta il nome: "BraLu"
# 2. Il codice è vuoto all'inizio (`None`)
# 3. Non è visibile all'inizio (`False`)
# 4. L'intervallo di ping è 5 secondi di default
# 5. Chiama autentica() per registrarsi sul server
# 6. Chiama gioca() per iniziare a giocare

import requests
import time
import random

class Giocobot:
    def __init__(self):
        self.name = "BraLu"       # nome del bot
        self.codice = None         # codice di autenticazione (vuoto all'inizio)
        self.visibile = False      # visibilità del bot (falsa all'inizio)
        self.ping_interval = 5     # secondi tra un ping e l'altro
        self.autentica()           # si registra sul server
        self.gioca()               # inizia a giocare

    def autentica(self):
        # chiama il server con il nome del bot e converte la risposta in json
        data = requests.get("https://sososisi.isonlab.net/api/auth", params={"name": self.name}).json()
        self.codice = data["code"]                    # salva il codice restituito dal server
        self.ping_interval = data.get("pingEverySeconds", 5)  # salva l'intervallo di ping
        print("Autenticato:", self.codice)
        time.sleep(self.ping_interval)                # aspetta prima di iniziare, altrimenti il codice viene distrutto

    def gioca(self):
        while True:  # loop infinito
            try:
                # fa il ping al server dicendo che è visibile e converte la risposta in json
                data = requests.get("https://sososisi.isonlab.net/api/ping", params={"code": self.codice, "visible": "visible"}).json()
                print("Ping:", data)

                if not data.get("ok"):   # se il ping fallisce
                    self.autentica()     # si ri-autentica
                    continue             # riparte dall'inizio del loop

                self.visibile = data["visible"]  # aggiorna lo stato di visibilità

                if self.visibile:  # spara solo se è visibile
                    # chiede la lista dei giocatori connessi e converte la risposta in json
                    data = requests.get("https://sososisi.isonlab.net/api/players", params={"code": self.codice}).json()
                    nemici = []  # lista vuota dei nemici

                    for p in data.get("players", []):  # scorre tutti i giocatori
                        if p["name"] != self.name and p.get("visible"):  # esclude se stesso e i non visibili
                            nemici.append(p)  # aggiunge il nemico alla lista

                    if nemici:  # se ci sono nemici
                        inizio = time.time()  # salva il momento attuale
                        while time.time() - inizio < self.ping_interval - 1:  # spara finché non manca 1 secondo al ping
                            target = random.choice(nemici)["name"]  # sceglie un nemico a caso
                            data = requests.get("https://sososisi.isonlab.net/api/fire", params={"code": self.codice, "target": target}).json()
                            print("Sparato a", target, "-", data)
                            if not data.get("ok"):  # se lo sparo fallisce
                                break               # esce dal loop di sparo
                            time.sleep(0.3)         # aspetta 0.3 secondi tra un colpo e l'altro

            except Exception as e:
                print("Errore:", e)  # stampa l'errore e continua senza crashare

            time.sleep(1)  # aspetta 1 secondo prima del prossimo ping

Giocobot()  # crea il bot e lo avvia












