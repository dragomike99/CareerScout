import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from groq import Groq

from env_loader import load_env

load_env()

# === CONFIGURACIÓN GLOBAL (desde .env, no versionado) ===
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

if not GROQ_API_KEY:
    raise SystemExit("Falta GROQ_API_KEY en el archivo .env")

MI_PERFIL = """
Soy estudiante de Ingeniería y Física, además de Cineasta. 
Experto en lógica técnica y narrativa creativa. Manejo Python, 
edición de video profesional y resolución de problemas de ingeniería.
"""

client = Groq(api_key=GROQ_API_KEY)

def enviar_telegram(mensaje):
    """Envía el reporte final a tu celular."""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": mensaje, "parse_mode": "Markdown"}
    requests.post(url, json=payload)

def analizar_con_ia(titulo, descripcion):
    """Usa Llama 3.3 para evaluar la vacante."""
    prompt = f"""
    Evalúa el match entre mi perfil y esta vacante.
    MI PERFIL: {MI_PERFIL}
    VACANTE: {titulo}
    DESCRIPCIÓN: {descripcion[:1500]}
    
    Responde EXACTAMENTE en este formato:
    PUNTUACIÓN: [0-100]
    RAZÓN: [1 frase]
    CV: [1 consejo para mi CV]
    """
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        return completion.choices[0].message.content
    except:
        return "Error en IA"

def scout_linkedin():
    print("🔎 Iniciando búsqueda de oportunidades...")
    chrome_options = Options()
    chrome_options.add_argument("--headless") # Oculto para ahorrar recursos
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    # Buscamos Video Editor en España (puedes cambiar el rol o lugar)
    url = "https://www.linkedin.com/jobs/search/?keywords=Video%20Editor&location=España&f_WT=2"
    driver.get(url)
    
    try:
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".base-card")))
        tarjetas = driver.find_elements(By.CSS_SELECTOR, ".base-card")

        for t in tarjetas[:3]: # Analizamos las 3 primeras para probar
            titulo = t.find_element(By.CSS_SELECTOR, ".base-search-card__title").text.strip()
            empresa = t.find_element(By.CSS_SELECTOR, ".base-search-card__subtitle").text.strip()
            link = t.find_element(By.TAG_NAME, "a").get_attribute("href")

            # Cargar descripción
            t.click()
            time.sleep(2)
            try:
                desc = driver.find_element(By.CSS_SELECTOR, ".show-more-less-html__markup").text
            except:
                desc = "Sin descripción"

            print(f"Analizando: {titulo}...")
            analisis = analizar_con_ia(titulo, desc)
            
            # Lógica de Notificación: Si la puntuación es alta (ej: > 70)
            # Extraemos el número del texto de la IA de forma simple
            try:
                score = int(''.join(filter(str.isdigit, analisis.split('\n')[0])))
            except:
                score = 0

            if score >= 70:
                mensaje_telegram = f"🎯 *¡NUEVO MATCH! ({score}%)*\n\n*Puesto:* {titulo}\n*Empresa:* {empresa}\n\n{analisis}\n\n🔗 [Ver vacante]({link})"
                enviar_telegram(mensaje_telegram)
                print(f"✅ ¡Match de {score}%! Notificación enviada a Telegram.")
            else:
                print(f"❌ Match bajo ({score}%). Saltando...")

    except Exception as e:
        print(f"Ocurrió un error: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    scout_linkedin()