"""Inspección detallada de la respuesta de Tavily API"""
import sys
import os
from dotenv import load_dotenv
import json

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

from tavily import TavilyClient

# Inicializar cliente
client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Realizar búsqueda de prueba
print("=" * 70)
print("INSPECCIÓN COMPLETA DE TAVILY API")
print("=" * 70)

query = "mejores canales YouTube Python 2025"
print(f"\nConsulta: {query}\n")

# Búsqueda con todas las opciones
response = client.search(
    query=query,
    max_results=5,
    include_answer=True,
    search_depth="basic",
    include_domains=[],
    exclude_domains=[],
    include_images=False,
    include_raw_content=False
)

print("\n" + "=" * 70)
print("ESTRUCTURA COMPLETA DE LA RESPUESTA")
print("=" * 70)
print(json.dumps(response, indent=2, ensure_ascii=False)[:2000])
print("\n... (truncado)\n")

print("\n" + "=" * 70)
print("CAMPOS DISPONIBLES")
print("=" * 70)
for key in response.keys():
    print(f"  - {key}: {type(response[key])}")

print("\n" + "=" * 70)
print("ANÁLISIS DE RESULTADOS")
print("=" * 70)

if 'results' in response:
    print(f"\nTotal de resultados: {len(response['results'])}")

    for i, result in enumerate(response['results'], 1):
        print(f"\n--- Resultado {i} ---")
        for key, value in result.items():
            if isinstance(value, str) and len(value) > 100:
                print(f"  {key}: {value[:100]}... ({len(value)} chars)")
            else:
                print(f"  {key}: {value}")

print("\n" + "=" * 70)
print("RESPUESTA GENERADA POR TAVILY (answer)")
print("=" * 70)
if 'answer' in response:
    print(f"\n{response['answer']}\n")
else:
    print("\nNo hay campo 'answer' en la respuesta\n")

print("=" * 70)
print("OPCIONES DE CONFIGURACIÓN DISPONIBLES")
print("=" * 70)
print("""
1. search_depth:
   - "basic" (rápido, menos resultados)
   - "advanced" (más profundo, mejores resultados)

2. max_results:
   - Número de resultados (1-20)

3. include_images:
   - True/False (incluir URLs de imágenes)

4. include_raw_content:
   - True/False (contenido HTML completo)

5. include_domains:
   - Lista de dominios a incluir (ej: ["youtube.com"])

6. exclude_domains:
   - Lista de dominios a excluir

7. include_answer:
   - True/False (resumen generado por IA)
""")
