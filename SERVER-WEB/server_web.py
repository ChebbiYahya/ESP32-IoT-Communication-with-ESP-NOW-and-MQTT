import network  # Importation du module pour la gestion du WiFi
import socket  # Importation du module pour gérer les connexions réseau
from machine import Pin  # Importation du module pour gérer les broches GPIO de l'ESP32
import dht  # Importation du module pour le capteur DHT11

# Connexion WiFi
wlan = network.WLAN(network.STA_IF)  # Création d'un objet WLAN en mode client (STA_IF pour station)
wlan.active(True)  # Activation du module WiFi
wlan.connect('null', 'yahya123')  # Connexion à un réseau WiFi avec le nom et mot de passe donnés
while not wlan.isconnected():  # Tant que la connexion n'est pas établie
    pass  # On attend la connexion
print("Connecté au réseau WiFi.")  # Affichage du message une fois connecté

# Afficher l'adresse IP
ip_address = wlan.ifconfig()[0]  # Récupère l'adresse IP de l'ESP32 (la première valeur retournée)
print("Adresse IP de l'ESP32:", ip_address)  # Affiche l'adresse IP de l'ESP32 dans la console

# Initialisation du capteur DHT11 (assure-toi que la broche est correcte)
sensor = dht.DHT11(Pin(14))  # Initialisation du capteur DHT11 sur la broche GPIO 16. Change la broche si nécessaire

# Initialisation du relais
relay = Pin(2, Pin.OUT)  # Initialisation du relais sur la broche GPIO 2 en mode sortie

# Création du serveur web
addr = socket.getaddrinfo('0.0.0.0', 8081)[0][-1]  # Création d'un serveur qui écoute sur toutes les adresses IP disponibles (0.0.0.0) et le port 8081
s = socket.socket()  # Création d'un objet socket pour accepter les connexions
s.bind(addr)  # Lier l'adresse et le port au serveur
s.listen(1)  # Le serveur commence à écouter les connexions, avec un maximum de 1 connexion en attente
print('Serveur web lancé sur', addr)  # Affiche l'adresse et le port du serveur

while True:  # Boucle infinie pour gérer les connexions entrantes
    cl, addr = s.accept()  # Accepte la connexion d'un client et récupère son adresse
    print('Client connecté:', addr)  # Affiche l'adresse du client connecté

    request = cl.recv(1024).decode()  # Récupère la requête HTTP envoyée par le client (limité à 1024 octets)
    print("Requête reçue:", request)  # Affiche la requête pour débogage

    # Envoi de l'en-tête HTTP pour répondre au client
    cl.send('HTTP/1.0 200 OK\r\n')  # Code de réponse HTTP
    cl.send('Content-Type: text/html\r\n\r\n')  # Type de contenu de la réponse (HTML)
    cl.send('<html><body>')  # Début du corps HTML
    cl.send('<h1>ESP32 Server</h1>')  # Titre de la page web

    # Afficher l'adresse IP de l'ESP32 sur la page web
    cl.send('<p>Adresse IP de l\'ESP32 : {}</p>'.format(ip_address))

    # Lecture du capteur DHT11
    try:
        sensor.measure()  # Mesure des valeurs du capteur
        temp = sensor.temperature()  # Récupère la température mesurée
        hum = sensor.humidity()  # Récupère l'humidité mesurée
        cl.send('<p>Temperature: {} C</p>'.format(temp))  # Affiche la température sur la page web
        cl.send('<p>Humidity: {} %</p>'.format(hum))  # Affiche l'humidité sur la page web
    except Exception as e:
        cl.send('<p>Erreur lors de la lecture du capteur: {}</p>'.format(e))  # En cas d'erreur, affiche un message d'erreur

    # Contrôle du relais via l'URL
    if 'relay_on' in request:  # Si la requête contient 'relay_on'
        relay.value(1)  # Allumer le relais (valeur 1 pour allumer)
        cl.send('<p>Relais allume</p>')  # Affiche un message confirmant l'activation du relais
    elif 'relay_off' in request:  # Si la requête contient 'relay_off'
        relay.value(0)  # Éteindre le relais (valeur 0 pour éteindre)
        cl.send('<p>Relais eteint</p>')  # Affiche un message confirmant l'extinction du relais

    # Liens pour contrôler le relais sur la page web
    cl.send('<button type="button"><a href="/relay_on">Allumer le relais</a></button>')  # Lien pour allumer le relais
    cl.send('<button type="button"><a href="/relay_off">Eteindre le relais</a></button>')  # Lien pour éteindre le relais

    cl.send('</body></html>')  # Fin du corps HTML
    cl.close()  # Ferme la connexion avec le client
