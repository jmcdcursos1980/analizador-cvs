# MP-05: Analizador de Currículums con IA

## 📋 Descripción
Sistema que extrae automáticamente la información clave de un currículum en PDF utilizando inteligencia artificial (Gemini). Ideal para reclutadores y áreas de RRHH que necesitan procesar CVs rápidamente.

## 🎯 ¿Qué hace?
- Lee un currículum en formato PDF
- Extrae: nombre, experiencia, habilidades, educación y resumen
- Muestra los resultados en pantalla de forma estructurada

## 🧠 Tecnología
- **Gemini AI** (Google)
- **Python 3.12+**
- **PyPDF2** para leer PDFs

## 📦 Instalación
```bash
git clone https://github.com/jmcdcursos1980/analizador-cvs.git
cd analizador-cvs
python -m venv env
env\Scripts\activate
pip install -r requirements.txt

⚙️ Configuración
Copia .env.ejemplo como .env

Agrega tu API Key de Google Gemini

🚀 Cómo usar
Coloca tu currículum en PDF como cv.pdf en la carpeta

Ejecuta: python app.py

Los datos extraídos se mostrarán en pantalla

📊 Ejemplo de salida
Nombre: camila
💼 Experiencia: Asistente - U.E.P. Colegio el buen estudiante
🛠️ Habilidades: word, Excel, Gestión académica
🎓 Educación: Profesora de Informática

Ventajas
Ahorra tiempo en el análisis de CVs

Extracción estructurada y consistente

Ideal para reclutadores y RRHH

📄 Licencia
MIT

👤 Autor
jmcdcursos
Jose maestre