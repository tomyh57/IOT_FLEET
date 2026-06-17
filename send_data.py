import requests
import time
import random
from datetime import datetime

# URL du webhook n8n en mode test
URL = "http://localhost:5678/webhook-test/sensor-data"

print("Démarrage du générateur de données IoT...")

try:
    while True:
        # 1. Génération de données aléatoires cohérentes avec notre schéma
        data = {
            "id_evenement": f"EVT-{random.randint(1000, 9999)}",
            "id_capteur": random.randint(1, 5),          # Simule 5 capteurs différents
            "valeur_mesure": round(random.uniform(15.0, 35.0), 2), # Température entre 15°C et 35°C
            "timestamp": datetime.utcnow().isoformat() + "Z"       # Format ISO pour MongoDB
        }

        # 2. Envoi de la requête POST au webhook n8n
        try:
            response = requests.post(URL, json=data)
            
            if response.status_code == 200:
                print(f"[{datetime.now()}] Envoyé avec succès : {data}")
            else:
                print(f"[{datetime.now()}] Erreur n8n (Code {response.status_code}) : {response.text}")
                
        except requests.exceptions.ConnectionError:
            print(f"[{datetime.now()}] Erreur : Impossible de joindre n8n. Vérifie que le conteneur tourne.")

        # 3. Pause de 5 secondes avant le prochain envoi
        time.sleep(5)

except KeyboardInterrupt:
    print("\nArrêt du script.")