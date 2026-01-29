"""Test de la búsqueda mejorada"""
import sys
import os
from dotenv import load_dotenv

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

from agent.tools import buscar_en_internet

print("=" * 70)
print("TEST DE BÚSQUEDA MEJORADA")
print("=" * 70)

# Test 1: Búsqueda de canales de YouTube (debería usar advanced + 10 resultados)
print("\n1. Búsqueda de canales de YouTube:")
print("-" * 70)
result = buscar_en_internet("mejores canales YouTube Python 2025")
print(result)

print("\n" + "=" * 70)
print("\n2. Búsqueda general (debería usar basic + 8 resultados):")
print("-" * 70)
result2 = buscar_en_internet("qué es inteligencia artificial")
print(result2[:800] + "..." if len(result2) > 800 else result2)

print("\n" + "=" * 70)
print("TEST COMPLETADO")
print("=" * 70)
