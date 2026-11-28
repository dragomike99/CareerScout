
-------------------------------------------------------------------

🚀 Career Scout - IA Job Matching Tool

Career Scout es un proyecto de ingeniería de software diseñado para automatizar la búsqueda de empleo y el análisis de compatibilidad (Match Score) entre vacantes y perfiles profesionales híbridos.

🛠️ Bases del Proyecto y Arquitectura
1. Infraestructura de Desarrollo

Lenguaje: Python 3.13 (Versión oficial de Windows).

Entorno Virtual (venv): Se utiliza para aislar las librerías del proyecto y evitar conflictos de versiones (especialmente con entornos como MSYS2).

Gestor de Paquetes: pip actualizado para manejar instalaciones de archivos binarios (wheels).

---------------------------------------------------------------------

2. Módulo de Extracción (Web Scraping)

Selenium 4: Motor principal para la automatización del navegador Chrome.

WebDriver Manager: Biblioteca que automatiza la descarga y actualización del driver de Chrome, eliminando la necesidad de configuraciones manuales de rutas.

Estrategia de Búsqueda: Navegación por el portal público de LinkedIn con filtros dinámicos por URL (f_WT=2 para trabajo remoto) para minimizar el riesgo de bloqueos.

-------------------------------------------------------------------------

3. Módulo de Inteligencia Artificial (El Cerebro)

Groq API: Elegido sobre Gemini por su alta velocidad de inferencia y mayor estabilidad en el plan gratuito.

Modelo: Llama-3.3-70b-versatile.

Por qué: Sus 70 mil millones de parámetros permiten entender el valor de un perfil híbrido (Ingeniería + Cine) con mayor precisión que modelos más pequeños.

Prompt Engineering: Estructura de instrucciones diseñada para devolver datos específicos (Score, Justificación, Mejora de CV).

---------------------------------------------------------------------------

📝 Resumen del Progreso Técnico

Limpieza de Sistema: Se eliminaron versiones redundantes de Python para asegurar que el comando python apunte a la versión 3.13 estable.

Configuración de PATH: Se configuraron las variables de entorno de Windows para permitir el uso de scripts de automatización en PowerShell.

Hito de Scraper: Se logró extraer con éxito títulos de empleo reales de LinkedIn en tiempo real.

Hito de IA: Se configuró la comunicación con Groq, validando que el modelo entiende y valora el perfil del usuario.

-----------------------------------------------------------------------------

🚦 Próximos Pasos para Optimización

[ ] Módulo de Notificación: Integrar un Bot de Telegram para recibir alertas en el móvil cuando el Match Score sea > 80%.

[ ] Persistencia de Datos: Guardar los empleos ya analizados en un archivo CSV o base de datos ligera (SQLite) para no repetir análisis de la misma vacante.

[ ] Manejo de Antiscraping: Implementar pausas aleatorias y rotación de User-Agents más avanzada si LinkedIn empieza a mostrar CAPTCHAs.

[ ] Filtro de Roles: Optimizar la búsqueda para encontrar roles de Creative Technologist o Technical Director en el área de VFX/Cine.

------------------------------------------------------------------------------

💻 Comandos Útiles (Referencia Rápida)

Activar Entorno: .\venv\Scripts\Activate.ps1

Correr Scraper: python scraper_linkedin.py

Actualizar Librerías: pip install --upgrade selenium webdriver-manager groq

correr el nuevo scrapper: python CareerScout_Pro.py