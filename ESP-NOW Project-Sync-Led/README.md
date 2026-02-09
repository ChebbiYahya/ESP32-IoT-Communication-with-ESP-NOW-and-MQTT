# ESP-NOW Project-Sync-Led

![Schéma/Photo](image.png)

Synchronisation d'un **LED** sur le récepteur avec l'état d'un **bouton** sur l'émetteur via ESP‑NOW.

**Fichiers principaux**
- `espnow_led_sender.py` : lit un bouton et envoie son état.
- `espnow_led_receiver.py` : reçoit l'état et allume/éteint la LED.
- `Espnow_MAC_Address.py` : utilitaire pour afficher l'adresse MAC d'une carte.

**Matériel**
- 2x ESP32.
- 1x bouton poussoir (GPIO 15 sur l'émetteur).
- 1x LED (GPIO 22 sur le récepteur).

**Configuration à adapter**
- `espnow_led_sender.py` : remplacer `peer` par la MAC du récepteur.
- `espnow_led_receiver.py` : remplacer `peer` par la MAC de l'émetteur.
- Adapter les broches si besoin : bouton `GPIO 15`, LED `GPIO 22`.

**Point d'attention (bug dans le code actuel)**
- Dans `espnow_led_sender.py`, la variable `message` n'est pas définie. Il faut envoyer l'état du bouton, par exemple :
  - `message = 1 if current_button_state == 0 else 0` (si bouton en `PULL_UP`).
- Dans `espnow_led_receiver.py`, `esp.recv()` peut retourner `None`. Il faut vérifier `if msg:` avant de décoder.

**Exécution**
1. Déployer `espnow_led_sender.py` sur l'émetteur.
2. Déployer `espnow_led_receiver.py` sur le récepteur.
3. Lancer les deux scripts et tester l'allumage du LED.
