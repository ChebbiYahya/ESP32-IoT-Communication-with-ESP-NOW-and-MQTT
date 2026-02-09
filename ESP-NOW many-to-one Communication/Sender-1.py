import network  # Module pour gérer le réseau Wi-Fi
import aioespnow  # Module pour gérer la communication ESP-NOW de manière asynchrone
import asyncio  # Module pour la gestion des tâches asynchrones
import time  # Module pour gérer le temps (non utilisé directement ici, mais peut être utile)
import ujson  # Module pour la gestion du JSON (utilisé pour sérialiser les données)
from machine import Pin  # Module pour interagir avec les broches GPIO
import dht  # Module pour gérer le capteur DHT11

# Identifiant de la carte (peut être modifié pour chaque appareil)
BOARD_ID = 1

# Adresse MAC du récepteur (cible de l'envoi des données)
peer_mac = b'\x14+/\xc1\xeb`'

# Intervalle d'envoi des données en secondes
send_interval = 10

# Initialisation du capteur DHT11 sur la broche 14 (ajuster selon votre configuration)
dht_sensor = dht.DHT11(Pin(14))

# Initialisation du Wi-Fi en mode station (client)
sta = network.WLAN(network.STA_IF)
try:
    sta.active(True)  # Activer l'interface Wi-Fi
    sta.config(channel=1)  # Définir explicitement le canal Wi-Fi (si nécessaire)
    sta.disconnect()  # Se déconnecter de tout réseau Wi-Fi précédent
except OSError as err:
    print("Échec de l'initialisation du Wi-Fi:", err)  # Afficher l'erreur en cas de problème avec le Wi-Fi
    raise

# Initialisation de la communication ESP-NOW
e = aioespnow.AIOESPNow()
try:
    e.active(True)  # Activer ESP-NOW
except OSError as err:
    print("Échec de l'initialisation d'AIOESPNow:", err)  # Afficher l'erreur si l'initialisation échoue
    raise

# Ajouter le récepteur comme pair pour la communication ESP-NOW
try:
    e.add_peer(peer_mac)  # Ajouter l'adresse MAC du récepteur
except OSError as err:
    print("Échec de l'ajout du pair:", err)  # Afficher l'erreur si l'ajout du pair échoue
    raise

# Compteur pour l'identifiant de lecture (incrémente à chaque lecture)
reading_id = 0

# Fonction pour lire la température et l'humidité du capteur DHT11
def read_sensor_data():
    try:
        dht_sensor.measure()  # Effectuer une mesure
        temperature = dht_sensor.temperature()  # Récupérer la température
        humidity = dht_sensor.humidity()  # Récupérer l'humidité
        return temperature, humidity
    except Exception as err:
        print("Erreur de lecture du capteur DHT11:", err)
        return 0.0, 0.0  # Retourner des valeurs par défaut en cas d'erreur

# Fonction pour préparer les données des capteurs sous forme de dictionnaire et les sérialiser en JSON
def prepare_sensor_data():
    global reading_id  # Utiliser la variable globale reading_id
    temp, hum = read_sensor_data()
    data = {
        'id': BOARD_ID,  # Identifiant de la carte
        'temp': temp,  # Température lue
        'hum': hum,  # Humidité lue
        'readingId': reading_id  # Identifiant de la lecture (incrémenté à chaque lecture)
    }
    reading_id += 1  # Incrémenter l'identifiant de lecture
    return ujson.dumps(data).encode('utf-8')  # Sérialiser les données en JSON et les encoder en bytes

# Fonction asynchrone pour envoyer les messages de manière répétée
async def send_messages(e, peer):
    while True:
        try:
            # Préparer les données des capteurs et sérialiser
            message = prepare_sensor_data()
            # Envoyer les données en bytes (si l'envoi réussit)
            if await e.asend(peer, message, sync=True):
                print(f"Données envoyées: {message.decode('utf-8')}")
            else:
                print("Échec de l'envoi des données")
        except OSError as err:
            print("Erreur d'envoi:", err)  # Afficher l'erreur en cas d'échec
            await asyncio.sleep(5)  # Attendre 5 secondes avant de réessayer
        await asyncio.sleep(send_interval)  # Attendre avant le prochain envoi

# Fonction principale asynchrone
async def main(e, peer):
    try:
        await send_messages(e, peer)  # Lancer l'envoi des messages
    except Exception as err:
        print(f"Erreur dans le programme principal: {err}")
        await asyncio.sleep(5)  # Attendre avant de réessayer
        raise

# Lancer le programme asynchrone
try:
    asyncio.run(main(e, peer_mac))  # Exécuter la fonction principale
except KeyboardInterrupt:
    print("Arrêt de l'envoi des données...")  # Interruption du programme (Ctrl+C)
    e.active(False)  # Désactiver ESP-NOW
    sta.active(False)  # Désactiver le Wi-Fi