# Importation des modules nécessaires
import network  # Pour gérer la connexion Wi-Fi
import time  # Pour gérer les pauses et le temps
from umqtt.simple import MQTTClient  # Pour utiliser le protocole MQTT avec l'ESP32

# Fonction pour se connecter au réseau Wi-Fi
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)  # Créer un objet WLAN pour se connecter en mode station (STA)
    wlan.active(True)  # Activer le Wi-Fi
    wlan.connect('null', 'yahya123')  # Se connecter à un réseau Wi-Fi avec le SSID et mot de passe fournis
    while not wlan.isconnected():  # Tant que la connexion n'est pas établie
        print("Connexion au WiFi en cours...")  # Afficher un message de connexion
        time.sleep(1)  # Attendre 1 seconde avant de vérifier à nouveau
    print("WiFi connecté:", wlan.ifconfig())  # Afficher les informations de la connexion une fois établie

# Fonction pour initialiser le client MQTT et se connecter à un broker MQTT
def connect_mqtt():
    client = MQTTClient("esp32_subscriber", "broker.hivemq.com")  # Créer un client MQTT avec un identifiant unique et l'adresse du broker
    try:
        client.connect()  # Se connecter au broker MQTT
        print("Connecté au serveur MQTT")  # Afficher un message de succès
    except Exception as e:  # Si une erreur se produit lors de la connexion
        print("Erreur de connexion MQTT:", e)  # Afficher l'erreur
        time.sleep(5)  # Attendre 5 secondes avant de réessayer
        return None  # Retourner None en cas d'erreur
    return client  # Retourner l'objet client MQTT une fois la connexion réussie

# Fonction de rappel pour traiter les messages reçus sur le topic MQTT
def message_callback(topic, msg):
    print("Message reçu sur le topic", topic.decode(), ":", msg.decode())  # Afficher le message reçu et son topic

# Fonction pour souscrire à un topic et définir la fonction de rappel pour les messages reçus
def subscribe_to_topic(client):
    client.set_callback(message_callback)  # Définir la fonction de rappel pour les messages reçus
    client.subscribe("topic/esp32")  # Souscrire au topic "topic/esp32"
    print("Souscription au topic 'topic/esp32' réussie")  # Afficher un message de confirmation

# Programme principal
def main():
    connect_wifi()  # Appeler la fonction pour se connecter au Wi-Fi
    mqtt_client = connect_mqtt()  # Appeler la fonction pour se connecter au broker MQTT
    if mqtt_client:  # Si la connexion MQTT est réussie
        subscribe_to_topic(mqtt_client)  # Souscrire au topic pour recevoir des messages
        while True:  # Boucle infinie pour attendre les messages
            mqtt_client.wait_msg()  # Attendre et traiter les messages reçus

# Vérifier si ce fichier est exécuté directement (et non importé en tant que module)
if __name__ == "__main__":
    main()  # Appeler la fonction principale pour démarrer le programme