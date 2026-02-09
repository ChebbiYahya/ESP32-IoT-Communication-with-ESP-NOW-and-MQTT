import network
import espnow
import machine
import time

# Initialisation de l'interface Wi-Fi
sta = network.WLAN(network.STA_IF)  
sta.active(True)  # Active l'interface Wi-Fi
sta.disconnect()  # Déconnecte de tout réseau existant (non nécessaire si on utilise uniquement ESP-NOW)

# Initialisation d'ESP-NOW
esp = espnow.ESPNow()
esp.active(True)

# Définir l'adresse MAC du sender (émetteur)
peer = b'\x14+/\xc1\xeb`'
esp.add_peer(peer)  # Ajoute le sender comme pair pour la communication


timeout = 1  # Timeout de 1 seconde pour la réception

while True:
    start_time = time.ticks_ms()  # Temps actuel pour commencer le timeout
    while time.ticks_diff(time.ticks_ms(), start_time) < timeout * 1000:
        msg = esp.recv()  # Tentative de réception du message
        if msg:
            decoded_message = msg[1].decode('utf-8')  # Décoder le message en chaîne de caractères
            print(f"Message reçu: {decoded_message}")  # Afficher le message reçu

    # Petite pause pour ne pas surcharger la CPU
    time.sleep(0.1)
