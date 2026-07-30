import os
import json
import PyPDF2
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

def extraer_texto_pdf(ruta):
    texto = ""
    with open(ruta, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for pagina in reader.pages:
            texto += pagina.extract_text() or ""
    return texto

def analizar_cv(texto_cv):
    prompt = f"""
Extrae los datos del siguiente currículum en formato JSON.

ESTRUCTURA EXACTA:
{{
  "nombre": "",
  "experiencia": [],
  "habilidades": [],
  "educacion": [],
  "resumen": ""
}}

INSTRUCCIONES:
- Si no encuentras un campo, déjalo vacío.
- Devuelve SOLO el JSON.

TEXTO DEL CV:
{texto_cv[:3000]}
"""

    config = types.GenerateContentConfig(
        temperature=0.2,
        max_output_tokens=8000
    )

    respuesta = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
        config=config
    )

    return respuesta.text

def limpiar_respuesta(texto):
    texto = texto.strip()
    if '```json' in texto:
        texto = texto.split('```json')[1].split('```')[0].strip()
    elif '```' in texto:
        texto = texto.split('```')[1].split('```')[0].strip()
    return texto

if __name__ == "__main__":
    ruta_cv = "cv.pdf"
    
    if not os.path.exists(ruta_cv):
        print("⚠️ No se encontró el archivo cv.pdf")
    else:
        print("📄 Leyendo CV...")
        texto = extraer_texto_pdf(ruta_cv)
        
        if not texto.strip():
            print("❌ No se pudo extraer texto del PDF.")
        else:
            print("🤖 Analizando con Gemini...")
            respuesta = analizar_cv(texto)
            
            try:
                texto_limpio = limpiar_respuesta(respuesta)
                datos = json.loads(texto_limpio)
                
                print("\n" + "="*60)
                print("📋 DATOS EXTRAÍDOS DEL CV")
                print("="*60)
                print(f"👤 Nombre: {datos.get('nombre', 'N/A')}")
                print("\n💼 Experiencia:")
                for exp in datos.get('experiencia', []):
                    print(f"  - {exp}")
                print("\n🛠️ Habilidades:")
                for hab in datos.get('habilidades', []):
                    print(f"  - {hab}")
                print("\n🎓 Educación:")
                for edu in datos.get('educacion', []):
                    print(f"  - {edu}")
                print(f"\n📝 Resumen: {datos.get('resumen', 'N/A')}")
                print("="*60)
                
            except Exception as e:
                print(f"❌ Error al procesar la respuesta: {e}")
                print("Respuesta cruda:", respuesta)