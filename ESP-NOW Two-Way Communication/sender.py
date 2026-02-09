import network  # Importation du module pour gérer les réseaux Wi-Fi
import aioespnow  # Importation de la bibliothèque AIOESPNow pour la communication ESP-NOW
import asyncio  # Importation de la bibliothèque pour gérer les tâches asynchrones
import time  # Importation du module pour gérer les fonctions temporelles

# Initialisation du Wi-Fi en mode station (STA)
sta = network.WLAN(network.STA_IF)  # Crée une interface WLAN en mode station
sta.active(True)  # Active l'interface WLAN
sta.config(channel=1)  # Configure le canal Wi-Fi sur le canal 1 (utile si les paquets ne sont pas reçus)
sta.disconnect()  # Déconnecte toute connexion précédente

# Initialisation de AIOESPNow pour permettre la communication ESP-NOW
e = aioespnow.AIOESPNow()  # Crée une instance de AIOESPNow
try:
    e.active(True)  # Active la fonctionnalité ESP-NOW
except OSError as err:  # Si une erreur se produit
    print("Échec de l'initialisation de AIOESPNow :", err)  # Affiche l'erreur
    raise  # Lève l'erreur pour arrêter l'exécution du programme

# Adresse MAC du périphérique de l'autre côté
peer_mac = b'<\x8a\x1f\xa2\xab\xc4' # Adresse MAC du peer (exemple, pour une communication unicast)

# Ajout du peer pour assurer la fiabilité de la communication unicast
try:
    e.add_peer(peer_mac)  # Ajoute un périphérique pour la communication ESP-NOW
except OSError as err:  # Si une erreur se produit lors de l'ajout du peer
    print("Échec de l'ajout du peer :", err)  # Affiche l'erreur
    raise  # Lève l'erreur pour arrêter l'exécution du programme

# Fonction pour envoyer des messages
async def send_messages(e, peer):
    message_count = 0  # Définir la variable message_count avant l'utilisation
    while True: # Boucle infinie pour envoyer des messages
        try:
            message = f"Hello from ESP32 (1) #{message_count}"  # Création d'un message
            if await e.asend(peer, message, sync=True):  # Envoie du message de manière synchrone
                print(f"Message envoyé : {message}")  # Affiche le message envoyé
            else:
                print("Échec de l'envoi du message")  # Si l'envoi échoue
            message_count += 1  # Incrémente le compteur de messages
            await asyncio.sleep(1)  # Attend 1 seconde avant d'envoyer le prochain message
        except OSError as err:  # Si une erreur de communication se produit
            print("Erreur d'envoi :", err)  # Affiche l'erreur
            await asyncio.sleep(5)  # Attend 5 secondes avant de réessayer

# Fonction pour recevoir des messages
async def receive_messages(e):
    while True:  # Boucle infinie pour recevoir des messages
        try:
            async for mac, msg in e:  # Attends les messages reçus et leur adresse MAC
                print(f"Reçu de {mac.hex()}: {msg.decode()}")  # Affiche le message reçu et l'adresse MAC
        except OSError as err:  # Si une erreur de communication se produit
            print("Erreur de réception :", err)  # Affiche l'erreur
            await asyncio.sleep(5)  # Attend 5 secondes avant de réessayer

# Fonction asynchrone pour imprimer les statistiques périodiquement
async def print_stats(e):
    last_time = time.time()
    while True: # Boucle infinie pour afficher les statistiques
        if time.time() - last_time >= 10: # Si l'intervalle de temps est dépassé
            stats = e.stats() # Récupère les statistiques ESP-NOW
            print("\nStatistiques ESP-NOW :")
            print(f"  Paquets envoyés : {stats[0]}")  # Affiche le nombre de paquets envoyés
            print(f"  Paquets livrés : {stats[1]}")  # Affiche le nombre de paquets livrés
            print(f"  Paquets perdus (TX) : {stats[2]}")  # Affiche le nombre de paquets perdus en transmission
            print(f"  Paquets reçus : {stats[3]}")  # Affiche le nombre de paquets reçus
            print(f"  Paquets perdus (RX) : {stats[4]}")  # Affiche le nombre de paquets perdus en réception
            last_time = time.time()
        await asyncio.sleep(1)

# Exécution du programme asynchrone
try:
    asyncio.run(asyncio.gather(send_messages(e, peer_mac), receive_messages(e), print_stats(e)))
except KeyboardInterrupt:
    print("Arrêt...")
    e.active(False)
    sta.active(False)