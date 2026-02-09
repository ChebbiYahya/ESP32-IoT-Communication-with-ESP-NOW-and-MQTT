import network  # Module pour gérer la connexion réseau (Wi-Fi)
import aioespnow  # Module pour gérer la communication sans fil ESP-NOW de manière asynchrone
import asyncio  # Module pour la gestion des tâches asynchrones
import ujson  # Module pour la gestion du JSON (sérialisation et désérialisation des données)
from machine import Pin, I2C  # Modules pour gérer les broches GPIO et la communication I2C
import ssd1306  # Module pour gérer l'écran OLED SSD1306 via I2C

# Initialisation de l'I2C pour l'écran OLED
try:
    # Configurer l'I2C avec les broches 22 (SCL) et 21 (SDA) ; ajustez si nécessaire
    i2c = I2C(0, scl=Pin(22), sda=Pin(21))
    # Initialiser l'écran OLED SSD1306 avec une résolution de 128x64 pixels et l'adresse I2C 0x3C
    display = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)
    print("SSD1306 initialized")  # Afficher un message lorsque l'écran OLED est initialisé avec succès
except Exception as err:
    # Si l'initialisation échoue, afficher l'erreur et arrêter le programme
    print("Échec de l'initialisation du SSD1306:", err)
    raise

# Initialisation du Wi-Fi en mode station (l'appareil se connecte à un réseau Wi-Fi)
sta = network.WLAN(network.STA_IF)
try:
    sta.active(True)  # Activer l'interface Wi-Fi
    sta.config(channel=1)  # Configurer explicitement le canal Wi-Fi (peut être ajusté selon le réseau)
    sta.disconnect()  # Se déconnecter de tout réseau Wi-Fi existant
except OSError as err:
    # Si l'initialisation du Wi-Fi échoue, afficher l'erreur et arrêter le programme
    print("Échec de l'initialisation du Wi-Fi:", err)
    raise

# Initialisation de la communication ESP-NOW pour permettre l'échange de données sans fil
e = aioespnow.AIOESPNow()
try:
    e.active(True)  # Activer ESP-NOW pour envoyer et recevoir des messages
except OSError as err:
    # Si l'initialisation échoue, afficher l'erreur et arrêter le programme
    print("Échec de l'initialisation d'AIOESPNow:", err)
    raise

# Adresses MAC des émetteurs (appareils envoyant les données)
sender_mac_1 = b'<\x8a\x1f\xa2\xab\xc4'  # Première adresse MAC de l'émetteur (Board ID=1)
sender_mac_2 = b'\xd4\xe9\xf4\xfa%T'  # Deuxième adresse MAC de l'émetteur (Board ID=2)

# Ajouter les pairs (émetteurs) pour la communication ESP-NOW
try:
    e.add_peer(sender_mac_1)  # Ajouter l'émetteur 1 comme pair
except OSError as err:
    # Si l'ajout échoue, afficher l'erreur
    print(f"Échec de l'ajout du pair {sender_mac_1.hex()}:", err)
    raise

try:
    e.add_peer(sender_mac_2)  # Ajouter l'émetteur 2 comme pair
except OSError as err:
    # Si l'ajout échoue, afficher l'erreur
    print(f"Échec de l'ajout du pair {sender_mac_2.hex()}:", err)
    raise

# Dictionnaire pour stocker les dernières lectures de chaque carte (émetteur)
board_readings = {
    1: {'temp': 0.0, 'hum': 0.0, 'readingId': 0},
    2: {'temp': 0.0, 'hum': 0.0, 'readingId': 0}
}

# Fonction pour mettre à jour l'écran OLED avec la température et l'humidité des deux cartes
def update_display():
    try:
        display.fill(0)  # Effacer l'écran OLED
        # Afficher les données de la carte 1
        display.text("Board 1:", 0, 0)
        display.text(f"Temp: {board_readings[1]['temp']:.1f} C", 0, 10)
        display.text(f"Hum: {board_readings[1]['hum']:.1f} %", 0, 20)
        # Afficher les données de la carte 2
        display.text("Board 2:", 0, 32)
        display.text(f"Temp: {board_readings[2]['temp']:.1f} C", 0, 42)
        display.text(f"Hum: {board_readings[2]['hum']:.1f} %", 0, 52)
        display.show()  # Mettre à jour l'écran OLED pour afficher les nouvelles données
        print("Display updated")  # Afficher un message sur la console indiquant que l'écran a été mis à jour
    except Exception as err:
        # Si une erreur se produit lors de la mise à jour de l'écran, afficher l'erreur
        print("Erreur lors de la mise à jour de l'écran:", err)

# Fonction asynchrone pour recevoir et traiter les messages ESP-NOW
async def receive_messages(e):
    print("Écoute des messages ESP-NOW...")
    while True:
        try:
            # Attendre et recevoir des messages des pairs (émetteurs)
            async for mac, msg in e:
                try:
                    # Décoder et parser le message JSON
                    json_str = msg.decode('utf-8')
                    data = ujson.loads(json_str)  # Convertir la chaîne JSON en dictionnaire
                    
                    # Extraire les paramètres du message
                    board_id = data['id']  # ID de la carte émettrice
                    temperature = data['temp']  # Température lue
                    humidity = data['hum']  # Humidité lue
                    reading_id = data['readingId']  # ID de la lecture
                    
                    # Stocker les données dans le dictionnaire 'board_readings' si la carte est 1 ou 2
                    if board_id in (1, 2):
                        board_readings[board_id] = {
                            'temp': temperature,
                            'hum': humidity,
                            'readingId': reading_id
                        }
                        # Mettre à jour l'écran OLED avec les nouvelles données
                        update_display()
                    
                    # Afficher les données sur le terminal MicroPython
                    print(f"\nReçu de {mac.hex()}:")
                    print(f"  Board ID: {board_id}")
                    print(f"  Température: {temperature} C")
                    print(f"  Humidité: {humidity} %")
                    print(f"  Reading ID: {reading_id}")
                except (ValueError, KeyError) as err:
                    # Si une erreur se produit lors du parsing JSON, afficher l'erreur
                    print(f"Erreur de parsing JSON: {err}")
        except OSError as err:
            # Si une erreur se produit lors de la réception, afficher l'erreur et attendre 5 secondes avant de réessayer
            print("Erreur de réception:", err)
            await asyncio.sleep(5)

# Fonction principale asynchrone
async def main(e):
    await receive_messages(e)  # Appeler la fonction pour recevoir et traiter les messages

# Lancer le programme asynchrone
try:
    asyncio.run(main(e))  # Exécuter la fonction principale
except KeyboardInterrupt:
    # Si l'utilisateur interrompt le programme (Ctrl+C), désactiver les interfaces et arrêter la réception des messages
    print("Arrêt de la réception des données...")
    e.active(False)  # Désactiver ESP-NOW
    sta.active(False)  # Désactiver le Wi-Fi