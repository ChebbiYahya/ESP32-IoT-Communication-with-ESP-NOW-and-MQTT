# ESP-NOW many-to-one Communication

![Schéma/Photo](image.png)

Projet de communication ESP‑NOW où **deux émetteurs** envoient des mesures DHT11 vers **un récepteur**. Le récepteur affiche les valeurs sur un écran OLED SSD1306 et les imprime sur la console.

**Fichiers principaux**
- `Sender-1.py` : émetteur 1, lit un DHT11 (GPIO 15) et envoie un JSON toutes les 10 s.
- `Sender-2.py` : émetteur 2, même logique avec `BOARD_ID = 2`.
- `receiver.py` : reçoit des messages des deux émetteurs, met à jour l'OLED et affiche les données.
- `Espnow_MAC_Address.py` : utilitaire pour afficher l'adresse MAC d'une carte.

**Matériel**
- 2x ESP32 + 2x DHT11.
- 1x ESP32 + écran OLED SSD1306 (I2C).

**Configuration à adapter**
- `receiver.py` : remplacer `sender_mac_1` et `sender_mac_2` par les MAC réelles des émetteurs.
- `Sender-1.py` / `Sender-2.py` : remplacer `peer_mac` par la MAC du récepteur (actuellement `FF:FF:FF:FF:FF:FF`).
- I2C OLED : `SCL=22`, `SDA=21` et adresse `0x3C` si votre écran est différent.
- DHT11 : GPIO 15 (adapter si nécessaire).

**Exécution**
1. Flasher MicroPython sur chaque ESP32.
2. Déployer `Sender-1.py` sur l'émetteur 1 et `Sender-2.py` sur l'émetteur 2.
3. Déployer `receiver.py` sur le récepteur OLED.
4. Lancer les scripts et vérifier l'affichage OLED.

**Remarques**
- Ce projet utilise `aioespnow` et `asyncio` pour gérer la réception asynchrone.
