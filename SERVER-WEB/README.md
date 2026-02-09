# SERVER-WEB

Serveur web minimal sur ESP32. Il affiche l'adresse IP, lit un DHT11 et permet de contrôler un relais via des liens HTTP.

**Fichier principal**
- `server_web.py` : serveur HTTP sur le port `8081` avec lecture DHT11 et contrôle de relais.

**Matériel**
- 1x ESP32.
- 1x DHT11 (GPIO 16 par défaut).
- 1x relais (GPIO 2 par défaut).

**Configuration à adapter**
- Remplacer `wlan.connect('null', 'yahya123')` par vos identifiants Wi‑Fi.
- Adapter les broches du DHT11 et du relais si besoin.

**Utilisation**
1. Déployer `server_web.py` sur l'ESP32.
2. Lancer le script et noter l'IP affichée dans la console.
3. Ouvrir un navigateur et accéder à `http://<ip>:8081/`.
4. Utiliser les liens `/relay_on` et `/relay_off` pour contrôler le relais.
