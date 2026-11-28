import time
import os

from google import genai

from env_loader import load_env

load_env()

# TU LLAVE AQUÍ (ahora desde .env)
LLAVE = os.getenv("GEMINI_API_KEY", "")
if not LLAVE:
    raise SystemExit("Falta GEMINI_API_KEY en el archivo .env")

client = genai.Client(api_key=LLAVE)

def probar_ia():
    print("Esperando 5 segundos para limpiar cuota...")
    time.sleep(5) # Pausa de seguridad
    print("Hablando con Gemini (Versión 1.5 Flash)...")
    
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash", 
            contents="Hola Gemini. Soy estudiante de Ingeniería y Cineasta. Dime en una frase por qué mi perfil es valioso."
        )
        print("\n--- Respuesta exitosa ---")
        print(response.text)
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    probar_ia()