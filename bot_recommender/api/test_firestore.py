# bot-recommender/api/test_firestore.py
import firebase_admin
from firebase_admin import credentials, firestore
import os

# Initialize Firebase Admin SDK
cred_path = os.path.join(os.path.dirname(__file__), "..", "C:/Users/HARSH/OneDrive/Desktop/Botify/botify-409-key.json")
cred = credentials.Certificate(cred_path)
firebase_admin.initialize_app(cred)

# Access Firestore
db = firestore.client()
bots = [doc.to_dict() for doc in db.collection("bots").stream()]
print(f"Fetched {len(bots)} bots")
for bot in bots:
    print(bot)