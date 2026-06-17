# 🚀 Pipeline IoT Fleet - Ingestion & Supervison DataOps

Ce projet implémente un pipeline d'ingestion de données de télémétrie IoT hautement disponible avec un mécanisme de **Dead Letter Queue (DLQ)** et d'alerte SMTP.

## 📋 Prérequis
* Docker et Docker Compose installés sur la machine.
* Un terminal (Bash ou PowerShell).

## 🔑 Variables d'environnement (`.env`)
Pour fonctionner, l'infrastructure nécessite un fichier `.env` à la racine du projet contenant les variables suivantes :

```env
# Configuration PostgreSQL
POSTGRES_USER=postgres
POSTGRES_PASSWORD=mon_mot_de_passe_secret
POSTGRES_DB=iot_fleet

# Configuration MongoDB
MONGO_INITDB_ROOT_USERNAME=root
MONGO_INITDB_ROOT_PASSWORD=mon_mongo_password