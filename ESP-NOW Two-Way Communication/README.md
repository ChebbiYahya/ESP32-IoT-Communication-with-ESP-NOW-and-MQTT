# ESP-NOW Two-Way Communication

![Schéma/Photo](image.png)

Communication **bidirectionnelle** entre deux ESP32 via ESP‑NOW. Chaque côté envoie un message, reçoit les messages et imprime des statistiques périodiques.

**Fichiers principaux**
- `sender.py` : envoie des messages et reçoit ceux du pair.
- `receiver.py` : même logique (les deux côtés sont symétriques).
- `Espnow_MAC_Address.py` : utilitaire pour afficher l'adresse MAC d'une carte.

**Matériel**
- 2x ESP32.

**Configuration à adapter**
- `sender.py` et `receiver.py` : remplacer `peer_mac` par la MAC de l'autre carte.
- Les scripts forcent le canal Wi‑Fi `1`. Assurez‑vous que les deux cartes utilisent le même canal.

**Point d'attention (bug dans le code actuel)**
- La variable `message_count` est utilisée mais jamais définie. Il faut l'initialiser (par exemple `message_count = 0`) avant la boucle d'envoi.

**Exécution**
1. Déployer `sender.py` sur la première carte et `receiver.py` sur la seconde.
2. Lancer les deux scripts et observer l'échange.

**Remarques**
- Ce projet utilise `aioespnow` et `asyncio`.
