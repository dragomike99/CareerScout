import time
import random
import requests
import os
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

# IMPORTAMOS TU PERFIL (Asegúrate de tener el archivo perfil.py con CV_TEXTO)
from perfil import CV_TEXTO

# === CONFIGURACIÓN DE CREDENCIALES (desde .env, no versionado) ===
GROQ_KEY = os.getenv("GROQ_API_KEY", "")
TG_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TG_ID = os.getenv("TELEGRAM_CHAT_ID", "")
HISTORIAL_FILE = "vistos.txt"

if not GROQ_KEY:
    raise SystemExit("Falta GROQ_API_KEY en el archivo .env")

client = Groq(api_key=GROQ_KEY)

# --- SISTEMA DE MEMORIA (EVITAR DUPLICADOS) ---
def ya_visto(link):
    if not os.path.exists(HISTORIAL_FILE):
        return False
    with open(HISTORIAL_FILE, "r") as f:
        return link in f.read()

def guardar_visto(link):
    with open(HISTORIAL_FILE, "a") as f:
        f.write(link + "\n")

# --- NOTIFICACIONES ---
def enviar_telegram(texto):
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TG_ID, "text": texto, "parse_mode": "Markdown"})

# --- CEREBRO (IA) ---
def analizar_ia(titulo, desc, cat):
    # Ajuste de rigor según categoría
    instrucciones = {
        "software": "SÉ ESTRICTO. Valora Junior/Entry level. Stack: Java, C++, Dart, MySQL.",
        "cine": "SÉ FLEXIBLE. Valora DaVinci Resolve, narrativa y experiencia en cortometrajes.",
        "audio": "SÉ FLEXIBLE. Valora Ableton, Audition y diseño sonoro.",
        "vfx": "SÉ FLEXIBLE. Valora la unión de FÍSICA/MATEMÁTICAS con CINE (VFX, Simulación, Color)."
    }
    
    prompt = f"""
    Actúa como reclutador experto. Evalúa el Match Score (0-100) para este candidato.
    
    PERFIL: {CV_TEXTO}
    VACANTE: {titulo}
    DESCRIPCIÓN: {desc[:1500]}
    
    CRITERIO: {instrucciones.get(cat, "Evalúa el potencial híbrido.")}
    
    Formato de respuesta:
    SCORE: [Número]%
    RAZÓN: [1 frase breve]
    TIP CV: [1 consejo específico]
    """
    try:
        res = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
        return res.choices[0].message.content
    except: return "SCORE: 0%\nError"

# --- MOTOR DE SCRAPING (LINKEDIN) ---
def ejecutar_scout():
    print("🚀 Career Scout v1.5 - Iniciando ciclo de búsqueda...")
    options = Options()
    # options.add_argument("--headless") # Actívalo para que trabaje en silencio
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # Búsquedas estratégicas (Rol, Categoría)
    busquedas = [
        ("Video Editor", "cine"),
        ("Sound Designer Film", "audio"),
        ("Colorista DaVinci", "cine"),
        ("Junior Software Engineer", "software"),
        ("Junior Flutter Developer", "software"),
        ("Unreal Engine Junior", "vfx"), # Mezcla cine y física/ingeniería
        ("VFX Pipeline", "vfx")         # Muy bien pagado para ingenieros cineastas
    ]
    
    paises = ["España", "Latinoamerica"]

    try:
        for pais in paises:
            for rol, cat in busquedas:
                print(f"\n🌍 Buscando {rol} en {pais}...")
                url = f"https://www.linkedin.com/jobs/search/?keywords={rol.replace(' ', '%20')}&location={pais}&f_WT=2"
                driver.get(url)
                time.sleep(random.uniform(4, 6))

                try:
                    tarjetas = driver.find_elements(By.CSS_SELECTOR, ".base-card")
                    for t in tarjetas[:3]:
                        link = t.find_element(By.TAG_NAME, "a").get_attribute("href").split('?')[0] # Limpiamos el link
                        
                        if ya_visto(link):
                            print(f"  ⏩ Ya analizado. Saltando...")
                            continue

                        # Clic dinámico (JavaScript) para evitar bloqueos
                        driver.execute_script("arguments[0].click();", t)
                        time.sleep(3)
                        
                        titulo = t.find_element(By.CSS_SELECTOR, ".base-search-card__title").text.strip()
                        empresa = t.find_element(By.CSS_SELECTOR, ".base-search-card__subtitle").text.strip()
                        
                        try: desc = driver.find_element(By.CSS_SELECTOR, ".show-more-less-html__markup").text
                        except: desc = ""

                        print(f"  🧐 Analizando: {titulo}...")
                        analisis = analizar_ia(titulo, desc, cat)
                        
                        try: score = int(''.join(filter(str.isdigit, analisis.split('%')[0])))
                        except: score = 0

                        # Umbrales diferenciados
                        umbral = 75 if cat == "software" else 55

                        if score >= umbral:
                            mensaje = f"🎯 *MATCH {cat.upper()} ({score}%)*\n\n*Puesto:* {titulo}\n*Empresa:* {empresa}\n\n{analisis}\n\n🔗 [Ver vacante]({link})"
                            enviar_telegram(mensaje)
                            print(f"    ✅ Notificación enviada!")
                        
                        guardar_visto(link) # Guardamos aunque el score sea bajo para no repetir

                except Exception as e:
                    print(f"  ⚠️ Error en este bloque: {e}")

    finally:
        driver.quit()
        print("\n✅ Ciclo finalizado.")

if __name__ == "__main__":
    ejecutar_scout()