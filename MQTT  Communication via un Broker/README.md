# MQTT Communication via un Broker

Exemple de publication et de souscription MQTT depuis un ESP32 via un broker public.

**Fichiers principaux**
- `mqtt_publish.py` : se connecte au Wi‑Fi puis publie un message toutes les 5 s sur `topic/esp32`.
- `mqtt_subscribe.py` : se connecte au Wi‑Fi puis s'abonne à `topic/esp32`.

**Matériel**
- 1 ou 2 ESP32 (un pour publier, un pour souscrire).

**Configuration à adapter**
- Remplacer `wlan.connect('null', 'yahya123')` par vos identifiants Wi‑Fi.
- Changer le broker ou le topic si nécessaire (par défaut `broker.hivemq.com` et `topic/esp32`).

**Exécution**
1. Déployer `mqtt_publish.py` sur un ESP32.
2. Déployer `mqtt_subscribe.py` sur un autre ESP32 (ou le même, si vous voulez tester séparément).
3. Lancer les scripts et vérifier que les messages reçus s'affichent.
