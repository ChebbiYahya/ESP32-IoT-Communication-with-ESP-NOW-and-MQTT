import network
from machine import Pin
import espnow
import utime
button_pin = Pin(16, Pin.IN, Pin.PULL_UP)
# Initialisation de l'interface Wi-Fi
sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.disconnect()  # Déconnecte de tout réseau Wi-Fi existant
# Initialisation de ESP-NOW
esp = espnow.ESPNow()
esp.active(True)
# Définir l'adresse MAC du récepteur
peer =b'\x14+\x2F\xc1\xeb`' # Adresse MAC du récepteur 
esp.add_peer(peer)


while True:
    current_button_state = button_pin.value()
    esp.send(peer, str(current_button_state).encode('utf-8'))
    print(f"Sending message: {current_button_state}")
    utime.sleep_ms(100)  # Petite pause avant de vérifier à nouveau
        

