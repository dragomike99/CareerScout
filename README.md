<p align="center">
  <img src="assets/careerscout-logo.png" alt="CareerScout Logo" width="200"/>
</p>

<h1 align="center">CareerScout</h1>

<p align="center">
  Herramienta de matching de empleos con inteligencia artificial:
  scraping de LinkedIn + evaluación de compatibilidad (Match Score) vía Groq
  + notificaciones por Telegram.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-GPL-3.0-blue.svg" alt="License: GPL-3.0"/>
  <img src="https://img.shields.io/badge/language-Python%203.13-blue.svg" alt="Python 3.13"/>
  <img src="https://img.shields.io/badge/status-initial--version-green.svg" alt="Status"/>
</p>

---

## ¿Qué es CareerScout?

CareerScout es un proyecto de software independiente diseñado para automatizar la búsqueda de empleo y el análisis de compatibilidad (**Match Score**) entre vacantes públicas y un perfil profesional híbrido. Fue desarrollado originalmente como herramienta propia y se conserva como proyecto independiente.

El proyecto combina tres módulos principales:

1. **Extracción de vacantes** — Navegación automatizada de LinkedIn Jobs mediante Selenium y ChromeDriver, con filtros dinámicos por URL (rol, ubicación, trabajo remoto `f_WT=2`).
2. **Análisis de IA** — Evaluación de cada vacante contra el perfil del usuario usando Groq (modelo Llama-3.3-70b-versatile), devolviendo un Match Score numérico (0–100 %), una justificación breve y un consejo específico para el CV.
3. **Notificaciones** — Envío de alertas por Telegram (Bot API) cuando el Match Score supera un umbral configurado.

## Funcionalidades verificadas

| Funcionalidad | Descripción |
|---------------|-------------|
| Scraping de LinkedIn | Extracción de ofertas de empleo de LinkedIn Jobs con Selenium 4 y ChromeDriver automatizado. |
| Análisis de compatibilidad | Envío del título, descripción y perfil al modelo Llama-3.3-70b-versatile vía API de Groq. |
| Match Score | Puntuación numérica (0–100 %) con razón y consejo para el CV. Umbrales diferenciados (75 % software, 55 % otras categorías). |
| Deduplicación | Registro de enlaces ya analizados en `vistos.txt` para no repetir vacantes. |
| Notificaciones Telegram | Envío de matches por Telegram Bot API cuando el score supera el umbral. |
| Carga segura de credenciales | Variables de entorno desde `.env` (no versionado) mediante `env_loader.py`, sin dependencias externas. |
| Scripts de prueba | `test_groq.py`, `test_gemini.py`, `test_telegram.py` para validar conexión con cada servicio. |

## Tecnologías utilizadas

| Categoría | Tecnología |
|-----------|------------|
| Lenguaje | Python 3.13 |
| Scraping | Selenium 4, webdriver-manager, ChromeDriver |
| IA / LLM | Groq API (modelo Llama-3.3-70b-versatile) |
| Notificaciones | Telegram Bot API |
| Gestión de secretos | Archivo `.env` (no versionado) + `env_loader.py` |
| Dependencias principales | `requests`, `selenium`, `webdriver-manager`, `groq`, `google-genai` |

## Instalación y configuración

1. Clona el repositorio:

   ```bash
   git clone https://github.com/dragomike99/CareerScout.git
   cd CareerScout
   ```

2. Crea y activa un entorno virtual:

   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\Activate.ps1
   # Linux/macOS:
   source venv/bin/activate
   ```

3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Configura las credenciales:

   - Copia `.env.example` a `.env`:

     ```bash
     copy .env.example .env   # Windows
     cp .env.example .env     # Linux/macOS
     ```

   - Edita `.env` y agrega tus claves reales:

     ```
     GROQ_API_KEY=tu_clave_de_groq
     GEMINI_API_KEY=tu_clave_de_gemini
     TELEGRAM_BOT_TOKEN=tu_token_de_bot
     TELEGRAM_CHAT_ID=tu_chat_id
     ```

   - ⚠️ El archivo `.env` **no se sube a GitHub** (está incluido en `.gitignore`). Nunca compartas tus claves reales.

5. Configura tu perfil profesional (`perfil.py`):

   - Copia la plantilla de ejemplo:

     ```bash
     copy perfil.py.example perfil.py   # Windows
     cp perfil.py.example perfil.py     # Linux/macOS
     ```

   - Edita `perfil.py` y completa `CV_TEXTO` con tu información profesional.

   - ⚠️ **Privacidad:** `perfil.py` puede contener datos personales. Está excluido del
     control de versiones mediante `.gitignore`. **Nunca hagas commit de `perfil.py`**
     con información real. Tu perfil personal permanece únicamente en tu entorno local.

6. Configura las variables de entorno (`.env`):

   - Copia `.env.example` a `.env`:

     ```bash
     copy .env.example .env   # Windows
     cp .env.example .env     # Linux/macOS
     ```

   - Edita `.env` y agrega tus claves reales:

     ```
     GROQ_API_KEY=tu_clave_de_groq
     GEMINI_API_KEY=tu_clave_de_gemini
     TELEGRAM_BOT_TOKEN=tu_token_de_bot
     TELEGRAM_CHAT_ID=tu_chat_id
     ```

   - ⚠️ El archivo `.env` **no se sube a GitHub** (está incluido en `.gitignore`). Nunca compartas tus claves reales.

## Forma de ejecución

- Ejecutar el motor principal (scraper + análisis de IA + notificaciones):

  ```bash
  python CareerScout_Pro.py
  ```

- Ejecutar el scraper alternativo de LinkedIn:

  ```bash
  python scraper_linkedin.py
  ```

- Probar conexión con Groq:

  ```bash
  python test_groq.py
  ```

- Probar conexión con Gemini:

  ```bash
  python test_gemini.py
  ```

- Probar envío por Telegram:

  ```bash
  python test_telegram.py
  ```

## Estado del proyecto

Proyecto en versión inicial. Funcionalidad core verificada: scraping de LinkedIn, análisis de IA con Groq, deduplicación y notificaciones por Telegram. Conservado como proyecto independiente.

## Limitaciones conocidas

- Depende de la estructura HTML de LinkedIn; cambios en el sitio pueden afectar el scraper.
- Requiere claves de API activas de Groq (y opcionalmente de Gemini y Telegram).
- El modo headless del navegador está comentado por defecto en `CareerScout_Pro.py`.
- No persiste resultados en base de datos; solo registra enlaces vistos en `vistos.txt`.
- `perfil.py` contiene información personal del autor original. Revisar y adecuar antes de uso público.

## Licencia

Este proyecto está bajo la **Licencia Pública General de GNU v3.0 (GPL-3.0)**. Consulta el archivo [`LICENSE`](LICENSE) para el texto completo.

Copyright (C) 2026 dragomike99.

Este programa es software libre: puedes redistribuirlo y/o modificarlo bajo los términos de la GNU General Public License publicada por la Free Software Foundation, ya sea la versión 3 de la Licencia, o (a tu opción) cualquier versión posterior.
