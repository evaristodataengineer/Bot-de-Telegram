"""Test final completo del agente refactorizado"""
import sys
import os
import time
from dotenv import load_dotenv

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

from agent.simple_agent import create_simple_agent, get_response

print("=" * 70)
print("TEST COMPLETO DEL AGENTE REFACTORIZADO")
print("=" * 70)

# Crear agente
agent, tools = create_simple_agent()
print(f"\n✓ Agente creado con {len(tools)} herramientas")
print(f"  Herramientas: {list(tools.keys())}\n")

# Test 1: Conversación simple
print("-" * 70)
print("TEST 1: Conversación Simple")
print("-" * 70)
start = time.time()
response = get_response(agent, tools, "Hola, ¿cómo estás?", user_id=1)
elapsed = time.time() - start
print(f"Tiempo: {elapsed:.2f}s")
print(f"Respuesta: {response}\n")

# Test 2: Calculadora
print("-" * 70)
print("TEST 2: Calculadora")
print("-" * 70)
start = time.time()
response = get_response(agent, tools, "Cuánto es 157 multiplicado por 23?", user_id=1)
elapsed = time.time() - start
print(f"Tiempo: {elapsed:.2f}s")
print(f"Respuesta: {response}\n")

# Test 3: Memoria conversacional
print("-" * 70)
print("TEST 3: Memoria Conversacional")
print("-" * 70)
start = time.time()
response = get_response(agent, tools, "¿Qué cálculo te pedí antes?", user_id=1)
elapsed = time.time() - start
print(f"Tiempo: {elapsed:.2f}s")
print(f"Respuesta: {response}\n")

# Test 4: Hora
print("-" * 70)
print("TEST 4: Consultar Hora")
print("-" * 70)
start = time.time()
response = get_response(agent, tools, "¿Qué hora es?", user_id=1)
elapsed = time.time() - start
print(f"Tiempo: {elapsed:.2f}s")
print(f"Respuesta: {response}\n")

# Test 5: Búsqueda en internet (si Tavily está configurado)
if os.getenv("TAVILY_API_KEY"):
    print("-" * 70)
    print("TEST 5: Búsqueda en Internet")
    print("-" * 70)
    start = time.time()
    response = get_response(agent, tools, "Busca información sobre Python 3.13", user_id=1)
    elapsed = time.time() - start
    print(f"Tiempo: {elapsed:.2f}s")
    print(f"Respuesta ({len(response)} caracteres):")
    print(response[:400] + "..." if len(response) > 400 else response)
    print()

print("=" * 70)
print("TESTS COMPLETADOS")
print("=" * 70)
