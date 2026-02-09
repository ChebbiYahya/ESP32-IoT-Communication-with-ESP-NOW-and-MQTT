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
    client = MQTTClient("esp32_publisher", "broker.hivemq.com")  # Créer un client MQTT avec un identifiant unique et l'adresse du broker
    try:
        client.connect()  # Se connecter au broker MQTT
        print("Connecté au serveur MQTT")  # Afficher un message de succès
    except Exception as e:  # Si une erreur se produit lors de la connexion
        print("Erreur de connexion MQTT:", e)  # Afficher l'erreur
        time.sleep(5)  # Attendre 5 secondes avant de réessayer
        return None  # Retourner None en cas d'erreur
    return client  # Retourner l'objet client MQTT une fois la connexion réussie

# Fonction pour publier un message MQTT sur un topic spécifique
def publish_message(client):
    try:
        client.publish("topic/esp32", "Hello from MQTT ESP32 EYA FATMA SOUHA")  # Publier un message sur le topic "topic/esp32"
        print("Message publié")  # Afficher un message de confirmation
    except Exception as e:  # Si une erreur se produit lors de la publication
        print("Erreur lors de la publication du message:", e)  # Afficher l'erreur

# Programme principal
def main():
    connect_wifi()  # Appeler la fonction pour se connecter au Wi-Fi
    mqtt_client = connect_mqtt()  # Appeler la fonction pour se connecter au broker MQTT
    if mqtt_client:  # Si la connexion MQTT est réussie
        while True:  # Boucle infinie pour publier un message en continu
            publish_message(mqtt_client)  # Publier un message
            time.sleep(5)  # Attendre 5 secondes avant de republier

        mqtt_client.disconnect()  # Se déconnecter du broker MQTT (ce code ne sera jamais atteint dans cette version)

# Vérifier si ce fichier est exécuté directement (et non importé en tant que module)
if __name__ == "__main__":
    main()  # Appeler la fonction principale pour démarrer le programme