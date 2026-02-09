# ESP-NOW One-way Communication

![Schéma/Photo](image.png)

Exemple minimal de communication **unidirectionnelle** via ESP‑NOW. Un émetteur envoie un message périodique, et un récepteur l'affiche dans la console.

**Fichiers principaux**
- `espnow_sender.py` : envoie un message texte (`"20°"`) en boucle.
- `espnow_receiver.py` : reçoit les messages et les affiche.
- `Espnow_MAC_Address.py` : utilitaire pour afficher l'adresse MAC d'une carte.

**Matériel**
- 2x ESP32.

**Configuration à adapter**
- `espnow_sender.py` : remplacer `peer` par la MAC du récepteur.
- `espnow_receiver.py` : remplacer `peer` par la MAC de l'émetteur.

**Exécution**
1. Déployer `espnow_sender.py` sur l'émetteur.
2. Déployer `espnow_receiver.py` sur le récepteur.
3. Lancer les deux scripts.

**Remarques**
- Ce projet utilise le module `espnow` (synchrone).
- Le message est envoyé toutes les 100 ms.
