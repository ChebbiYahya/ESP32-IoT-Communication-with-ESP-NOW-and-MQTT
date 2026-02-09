import network
from machine import Pin
import espnow
import utime

# Initialisation de l'interface Wi-Fi
sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.disconnect()  # Déconnecte de tout réseau Wi-Fi existant

# Initialisation de ESP-NOW
esp = espnow.ESPNow()
esp.active(True)

# Définir l'adresse MAC du récepteur
peer = b'<\x8a\x1f\xa2\xab\xc4'  # Adresse MAC du récepteur
esp.add_peer(peer)



while True:
        message = "20°"  # Message à envoyer (exemple : température)
        esp.send(peer, str(message).encode('utf-8'))  # Envoi du message en byte string
        print(f"Sending message: {message}")
        utime.sleep_ms(100)  # Petite pause avant de vérifier à nouveau
