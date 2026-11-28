import os

from google import genai

from env_loader import load_env

load_env()

LLAVE = os.getenv("GEMINI_API_KEY", "")
if not LLAVE:
    raise SystemExit("Falta GEMINI_API_KEY en el archivo .env")

client = genai.Client(api_key=LLAVE)

print("Consultando modelos disponibles para tu cuenta...")

try:
    # Listamos los modelos que tu llave tiene permiso de ver
    for model in client.models.list():
        print(f"-> Nombre técnico: {model.name} | Soporta generación: {model.supported_methods}")
except Exception as e:
    print(f"Error al listar: {e}")