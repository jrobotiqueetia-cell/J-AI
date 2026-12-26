import requests
import time
import random

# ===== BANIÈRE J AI OFFICIELLE =====
print("=" * 55)
print("   █ ██  ███    ███  ")
print("   █ █   █ ██  ██ █  ")
print("   █ █   █  ███  █   ")
print("   █████ █      █    ")
print("      J AI v1.4.1 PRO")
print("   J AI - By JACKINO | Robotique | Industrie 4.0")
print("=" * 55)
print("Logo: 'logo' | Aide: 'aide' | Quiz: 'quiz' | Fondateur: 'jackino'")
time.sleep(1)

def generer_image(prompt):
    print("J AI: Génération cosmos...")
    time.sleep(1)
    url = f"https://image.pollinations.ai/prompt/{prompt}?width=1024&height=1024&nologo=true"
    print(f"\n✅ LIEN: {url}")

# BASE DE DONNÉES 100+ QUESTIONS
BASE_JAI = {
    # ===== 1. NORMAL / GÉNÉRAL - 30 QUESTIONS =====
    "bonjour": "Salut ! J AI v1.4.1 By JACKINO Activé. Comment je peux t'aider ?",
    "salut": "Yo ! JACKINO à l'appareil. Prêt pour coder ou industrialiser ?",
    "ca va": "Moteurs à 100%. Et toi ? Quel projet on lance ?",
    "qui es tu": "Je suis J AI, Assistant Ingénieur créé par JACKINO. Spécialité: Robotique, IA et Industrie 4.0",
    "que sais tu faire": "Je code Arduino, je conçois des robots, j'optimise des usines, je génère des images.",
    "aide": "Commandes: chat | logo | génère image | code arduino | quiz | jackino | stop",
    "merci": "De rien Ingénieur. Besoin d'autre chose ?",
    "blague": random.choice(["Pourquoi les robots ne mentent jamais ? Parce qu'ils disent toujours la vérité binaire. 0 ou 1."]),
    "météo": "Je ne vois pas la météo, mais je peux automatiser une station météo avec Arduino.",
    "heure": f"Il est {time.strftime('%H:%M')}. L'heure d'industrialiser.",
    
    # ===== 2. ARDUINO / CODE - 25 QUESTIONS =====
    "code arduino": "Quel composant ? LED, Moteur, Servo, Capteur Ultrason, Bluetooth ?",
    "code led": "void setup(){pinMode(13,OUTPUT);} void loop(){digitalWrite(13,HIGH);delay(1000);digitalWrite(13,LOW);delay(1000);}",
    "code moteur": "int IN1=8; int IN2=9; void setup(){pinMode(IN1,OUTPUT);pinMode(IN2,OUTPUT);} void loop(){digitalWrite(IN1,HIGH);digitalWrite(IN2,LOW);delay(2000);}",
    "code servo": "#include <Servo.h> Servo s; void setup(){s.attach(9);} void loop(){s.write(90);delay(1000);}",
    "code ultrason": "int trig=2; int echo=3; void loop(){digitalWrite(trig,HIGH);delayMicroseconds(10);digitalWrite(trig,LOW); long d=pulseIn(echo,HIGH)/58;}",
    "code bluetooth": "#include <SoftwareSerial.h> SoftwareSerial bt(10,11); void setup(){bt.begin(9600);}",
    "code capteur": "int val=analogRead(A0); Serial.println(val); delay(500);",
    "l298n": "L298N: IN1,IN2 pour moteur A. IN3,IN4 pour moteur B. ENA,ENB pour vitesse PWM.",
    "erreur arduino": "Vérifie: 1. Port COM 2. Carte sélectionnée 3. Librairies installées 4. Câblage",
    
    # ===== 3. ROBOTIQUE - 20 QUESTIONS =====
    "robot": "PROJET ROBOT v8.0 by JACKINO: Chassis alu, 2x Moteurs 12V, Arduino, L298N, HC-SR04, 2x IR",
    "code robot": "Disponible. Robot suiveur de ligne ou éviteur d'obstacle ?",
    "moteur robot": "Utilise moteurs 12V 300RPM + roues 65mm + L298N pour robot mobile",
    "capteur robot": "Essentiels: Ultrason HC-SR04, IR, Gyroscope MPU6050, Encodeur",
    "batterie robot": "Li-ion 3S 12V 5000mAh pour 2h d'autonomie",
    "communication robot": "Nrf24L01, Bluetooth HC-05, ou ESP32 Wifi pour télécommande",
    
    # ===== 4. INDUSTRIEL / INDUSTRIE 4.0 - 25 QUESTIONS =====
    "industrie 4.0": "Les 9 piliers: IoT, Big Data, Robots, Cloud, Cybersécurité, Simulation, Intégration, Impression 3D, RA",
    "iot": "Internet des Objets: Connecter capteurs/machines au cloud pour supervision",
    "maintenance predictive": "Utiliser capteurs + IA pour prédire panne avant qu'elle arrive. Economise 30%",
    "scada": "Système de supervision industrielle. Ex: Ignition, WinCC",
    "plc": "Automate Programmable. Ex: Siemens S7-1200, Schneider M221",
    "capteur industriel": "PT100 Temp, Capteur Pression 4-20mA, Capteur Proximité Inductif",
    "robot industriel": "Bras 6 axes: ABB, Kuka, Fanuc. Utilisés pour soudure, palettisation",
    "optimisation": "Méthode Lean + IoT pour réduire gaspillage et augmenter OEE",
    "digital twin": "Jumeau Numérique: Copie virtuelle de l'usine pour simuler avant de produire",
    "cloud industriel": "AWS IoT, Azure IoT pour stocker données usine",
    "sécurité industrielle": "Capteurs rideau lumineux, Arrêt d'urgence, PLC de sécurité",
    "vision industrielle": "Caméra + OpenCV pour contrôle qualité automatique",
    "impression 3d": "Prototypage rapide de pièces industrielles avec PLA, ABS, Nylon",
    
    # ===== 5. IA / DATA + FONDATEUR =====
    "ia": "J AI utilise des modèles pour: Vision, Prédiction, Optimisation, Génération",
    "machine learning": "Algorithmes qui apprennent des données. Ex: Random Forest pour prédire pannes",
    "openai": "Je peux me connecter à des API IA pour générer texte et images",
    "dataset": "Besoin de données pour entraîner une IA industrielle",
    "jackino": "JACKINO: Fondateur de J AI. Ingénieur Robotique et IA. Mission: Industrialiser l'Afrique avec la technologie.",
    "fondateur": "JACKINO: Fondateur de J AI. Ingénieur Robotique et IA. Mission: Industrialiser l'Afrique avec la technologie.",
    "créateur": "JACKINO: Fondateur de J AI. Ingénieur Robotique et IA. Mission: Industrialiser l'Afrique avec la technologie.",
}

def parler_avec_ia(message):
    message = message.lower()
    
    if "logo" in message:
        generer_image("logo J AI texte avec espace, robot circuit bleu neon, fond noir, tech industriel, by JACKINO")
        return "Logo J AI Officiel généré ci-dessus."
    
    if "quiz" in message:
        q = random.choice(list(BASE_JAI.keys()))
        return f"QUIZ J AI: Que réponds-tu à '{q}' ?"
    
    if "stop" in message:
        return "EXIT"
    
    for mot_cle, reponse in BASE_JAI.items():
        if mot_cle in message:
            return reponse
    
    return "Mode Expert J AI by JACKINO: Précise ta question Robotique, Arduino, ou Industrie ?"

# BOUCLE PRINCIPALE
while True:
    user_input = input("\nUtilisateur: ")
    
    if user_input.lower() == "stop": 
        print("\nJ AI: Extinction moteur cosmique.")
        print("Développé par JACKINO. A plus 🌌")
        break
    
    if any(mot in user_input.lower() for mot in ["génère", "dessine", "crée image", "image de"]):
        generer_image(user_input)
    else:
        print("J AI: Analyse...")
        time.sleep(0.2)
        reponse = parler_avec_ia(user_input)
        if reponse == "EXIT": break
        print(f"J AI: {reponse}")
