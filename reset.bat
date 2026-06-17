@echo off
echo Arret des conteneurs et suppression des volumes en cours...
docker-compose down 

echo Redemarrage de l'environnement DataOps a neuf...
docker-compose up -d

echo Termine ! L'environnement est reinitialise et pret pour l'atelier.
pause