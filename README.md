# 🚀 Pipeline IoT Fleet - Ingestion & Supervision DataOps

Ce projet implémente un pipeline d'ingestion et de traitement de données de télémétrie IoT en temps réel. L'architecture est conçue selon les standards **DataOps** pour garantir une **haute disponibilité**, une **tolérance aux pannes (Fault Tolerance)** et une traçabilité stricte des anomalies via une **Dead Letter Queue (DLQ)**.

---

## 🏗️ Architecture du Pipeline

Le flux d'acquisition est orchestré par **n8n** et réalise les actions suivantes en parallèle :
1. **Ingestion :** Collecte des payloads de télémétrie via un point d'entrée HTTP Webhook.
2. **Nettoyage & Formatage :** Filtrage des en-têtes HTTP, extraction des variables métiers et typage strict des données via le nœud `Edit Fields`.
3. **Double Persistance (Fork) :**
   * **Stockage Relationnel (SQL) :** Insertion stricte dans **PostgreSQL** (idéal pour le décisionnel/BI).
   * **Stockage Document (NoSQL) :** Insertion flexible dans **MongoDB** (idéal pour l'historisation de masse).
4. **Dead Letter Queue (DLQ) :** Isolation automatique des messages corrompus ou des ruptures de service, avec routage vers un système d'alerte SMTP ciblant **Mailpit**.

---

## 🔑 Gestion des Secrets & Variables d'Environnement

Pour respecter les standards de sécurité industriels, **aucun identifiant n'est écrit en dur** dans les fichiers de configuration ou les nœuds du workflow. 

### 1. Fichier de configuration locale (`.env`)
Créez un fichier `.env` à la racine du projet (ce fichier est ignoré par Git via le `.gitignore`) :

```env
# Configuration PostgreSQL
POSTGRES_USER=dataops_user
POSTGRES_PASSWORD=secure_password_pg
POSTGRES_DB=dataops_relational

# Configuration MongoDB
MONGO_INITDB_ROOT_USERNAME=dataops_admin
MONGO_INITDB_ROOT_PASSWORD=secure_password_mongo