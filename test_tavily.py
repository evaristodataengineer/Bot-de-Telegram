"""Script de prueba para verificar que Tavily funciona correctamente"""
import sys
import os
from dotenv import load_dotenv

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Cargar variables de entorno
load_dotenv()

# Importar la función de búsqueda
from agent.tools import search_internet

# Realizar prueba
print("=" * 50)
print("TEST DE BÚSQUEDA CON TAVILY")
print("=" * 50)

api_key = os.getenv("TAVILY_API_KEY")
print(f"\nAPI Key configurada: {'Si' if api_key else 'No'}")
if api_key:
    print(f"API Key (primeros 10 caracteres): {api_key[:10]}...")

print("\nRealizando búsqueda de prueba...")
resultado = search_internet("Python programming language")

print("\nResultado:")
print(resultado)
print("\n" + "=" * 50)
print("TEST COMPLETADO")
print("=" * 50)
