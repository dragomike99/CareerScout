import os

from groq import Groq

from env_loader import load_env

load_env()

# PEGA AQUÍ TU LLAVE DE GROQ (ahora desde .env)
API_KEY = os.getenv("GROQ_API_KEY", "")
if not API_KEY:
    raise SystemExit("Falta GROQ_API_KEY en el archivo .env")

client = Groq(api_key=API_KEY)

def probar_ia():
    print("Hablando con Llama 3.3 a través de Groq...")
    
    try:
        chat_completion = client.chat.completions.create(
            # Hemos actualizado al modelo 3.3 que es el actual en Groq
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": "Soy estudiante de Ingeniería y Cineasta. Dime en una frase por qué mi perfil es valioso para una empresa de tecnología."
                }
            ],
        )
        print("\n--- Respuesta de la IA ---")
        print(chat_completion.choices[0].message.content)
        
    except Exception as e:
        print(f"❌ Error con Groq: {e}")

if __name__ == "__main__":
    probar_ia()