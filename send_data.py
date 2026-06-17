import requests
import time
import random
from datetime import datetime

# ==========================================
#               CONFIGURATION
# ==========================================
# Choisis l'URL selon ton mode dans n8n (Actif/Production ou bouton Execute)
URL_WEBHOOK = "http://localhost:5678/webhook/sensor-data" 

# 🚨 MODE DE TEST DATAOPS 🚨
# True  => Envoie des données tronquées (sans id_evenement) pour forcer le crash Postgres et tester le mail
# False => Envoie des données parfaites en boucle
SIMULER_ERREUR_DLQ = False 

# ==========================================
#          GÉNÉRATION DES DONNÉES
# ==========================================
def generer_payload(simulation_panne=False):
    timestamp_actuel = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    
    if simulation_panne:
        print("⚠️  [PROVOCKATION PANNE] : Génération d'une donnée sans 'id_evenement'...")
        # On omet volontairement 'id_evenement' pour faire planter la contrainte NOT NULL de Postgres
        # On garde un vrai chiffre pour id_capteur pour ne pas bloquer au nœud Edit Fields
        return {
            "id_capteur": random.randint(1, 5),
            "valeur_mesure": round(random.uniform(15.0, 35.0), 2),
            "timestamp": timestamp_actuel,
            "validation_statut": "VALIDE"
        }
    else:
        print("✅ [NORMAL] : Génération d'une donnée saine.")
        return {
            "id_evenement": f"EVT-{random.randint(1000, 9999)}",
            "id_capteur": random.randint(1, 5),
            "valeur_mesure": round(random.uniform(15.0, 35.0), 2),
            "timestamp": timestamp_actuel,
            "validation_statut": "VALIDE"
        }

# ==========================================
#             BOUCLE PRINCIPALE
# ==========================================
print("🚀 Script de simulation IoT démarré...")
print(f"Cible : {URL_WEBHOOK}")
print(f"Mode Erreur activé : {SIMULER_ERREUR_DLQ}\n")

try:
    while True:
        # 1. Génération de la donnée selon le mode choisi
        data = generer_payload(simulation_panne=SIMULER_ERREUR_DLQ)
        
        # 2. Envoi de la requête HTTP POST
        try:
            response = requests.post(URL_WEBHOOK, json=data, timeout=5)
            print(f"📡 Statut HTTP de réponse : {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Erreur de connexion au Webhook n8n : {e}")
            
        # 3. Pause de 5 secondes avant le prochain envoi
        print("😴 Attente de 5 secondes...\n")
        time.sleep(5)

except KeyboardInterrupt:
    print("\n🛑 Script arrêté par l'utilisateur.")