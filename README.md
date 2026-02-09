# ESP32 IoT Communication with ESP-NOW and MQTT - S2 (ESP32 / MicroPython)

![Aperçu](image.jpeg)

Ce dépôt regroupe des mini‑projets autour d'ESP‑NOW, MQTT et d'un petit serveur web sur ESP32. Chaque dossier contient un projet autonome avec son code source et, quand disponible, une image illustrative.

**Pré‑requis**
- ESP32 avec MicroPython.
- Modules MicroPython utilisés selon le projet : `espnow` ou `aioespnow`, `dht`, `ssd1306`, `umqtt.simple`, `ujson`.
- Matériel selon le projet : DHT11, écran OLED SSD1306, relais, bouton.

**Projets**
- `ESP-NOW many-to-one Communication` : deux émetteurs DHT11 envoient vers un récepteur qui affiche les mesures sur un OLED.
- `ESP-NOW One-way Communication` : envoi simple d'un message ESP‑NOW d'un émetteur vers un récepteur.
- `ESP-NOW Project-Sync-Led` : synchroniser un LED avec l'état d'un bouton via ESP‑NOW.
- `ESP-NOW Two-Way Communication` : envoi et réception bidirectionnels avec statistiques ESP‑NOW.
- `MQTT  Communication via un Broker` : publication et souscription MQTT via un broker public.
- `SERVER-WEB` : serveur web minimal sur ESP32, lecture DHT11 et contrôle d'un relais.

