"""
Herramientas (Tools) para el agente.
Aquí se definen todas las capacidades que el agente puede usar.
Refactorizado para LangChain 0.3+ (2025)
"""

from langchain_core.tools import tool
from datetime import datetime
import math
import time
import os

# Intentar importar Tavily
try:
    from tavily import TavilyClient
    TAVILY_AVAILABLE = True
except ImportError:
    TAVILY_AVAILABLE = False

# Caché para resultados de búsqueda
search_cache = {}
CACHE_DURATION = 3600  # 1 hora en segundos


@tool
def obtener_hora_actual(query: str = "") -> str:
    """Obtiene la fecha y hora actual. Úsala cuando el usuario pregunte qué hora es o qué día es hoy."""
    now = datetime.now()
    return f"Fecha y hora actual: {now.strftime('%d/%m/%Y %H:%M:%S')}"


@tool
def calculadora(expression: str) -> str:
    """
    Calculadora que evalúa expresiones matemáticas.
    Úsala para realizar cálculos matemáticos.
    Acepta expresiones como '2+2', 'sqrt(16)', '10*5', etc.
    Soporta funciones: sqrt, pow, sin, cos, tan, log, pi, e.

    Args:
        expression: La expresión matemática a evaluar (ej: "157*23", "sqrt(144)")

    Returns:
        str: El resultado del cálculo
    """
    try:
        # Diccionario de funciones matemáticas seguras
        safe_dict = {
            'sqrt': math.sqrt,
            'pow': math.pow,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log,
            'pi': math.pi,
            'e': math.e,
        }

        # Evaluar la expresión de forma segura
        result = eval(expression, {"__builtins__": {}}, safe_dict)
        return f"Resultado: {result}"
    except Exception as e:
        return f"Error al calcular: {str(e)}"


@tool
def contar_texto(text: str) -> str:
    """
    Cuenta el número de caracteres y palabras en un texto.
    Úsala cuando necesites contar palabras o caracteres.

    Args:
        text: El texto a analizar

    Returns:
        str: Número de caracteres y palabras
    """
    chars = len(text)
    words = len(text.split())
    return f"El texto tiene {chars} caracteres y {words} palabras."


@tool
def buscar_en_internet(query: str) -> str:
    """
    Busca información actualizada en internet usando Tavily AI.
    Úsala cuando necesites información actualizada, recursos, tutoriales, canales de YouTube,
    o cualquier dato que no conozcas. Tavily está diseñada específicamente para agentes de IA.

    Args:
        query: La consulta de búsqueda (ej: "mejores canales YouTube Python 2025")

    Returns:
        str: Resultados de la búsqueda con resumen y fuentes
    """
    if not TAVILY_AVAILABLE:
        return "La búsqueda en internet no está disponible. Instala: pip install tavily-python"

    # Verificar API key
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    if not tavily_api_key:
        return "Error: TAVILY_API_KEY no está configurada en el archivo .env. Obtén una gratis en https://tavily.com"

    # Verificar caché primero
    cache_key = query.lower().strip()
    if cache_key in search_cache:
        cached_time, cached_result = search_cache[cache_key]
        if time.time() - cached_time < CACHE_DURATION:
            return f"[Resultado en caché - actualizado hace {int((time.time() - cached_time) / 60)} minutos]\n\n{cached_result}"

    try:
        # Inicializar cliente de Tavily
        client = TavilyClient(api_key=tavily_api_key)

        # Detectar si la búsqueda es específica para mejorar resultados
        query_lower = query.lower()
        is_youtube_search = 'youtube' in query_lower or 'canal' in query_lower or 'video' in query_lower
        is_news_search = 'noticias' in query_lower or 'news' in query_lower or 'últimas' in query_lower

        # Configuración dinámica de búsqueda
        max_results = 10 if (is_youtube_search or is_news_search) else 8
        search_depth = "advanced" if (is_youtube_search or is_news_search) else "basic"

        # Realizar búsqueda mejorada
        response = client.search(
            query=query,
            max_results=max_results,
            include_answer=True,  # Tavily genera un resumen
            search_depth=search_depth,
            include_domains=["youtube.com"] if is_youtube_search else []
        )

        if not response or 'results' not in response:
            return "No se encontraron resultados para la búsqueda."

        # Formatear resultados con mejor estructura
        formatted = f"🔍 Búsqueda: '{query}'\n\n"

        # Agregar respuesta resumida de Tavily si está disponible
        if response.get('answer'):
            formatted += f"📝 Resumen IA:\n{response['answer']}\n\n"

        formatted += f"📌 Fuentes encontradas ({len(response['results'])} resultados):\n\n"

        for i, result in enumerate(response['results'], 1):
            title = result.get('title', 'Sin título')
            content = result.get('content', 'Sin descripción')
            url = result.get('url', '')
            score = result.get('score', 0)

            # Mostrar más contenido para búsquedas específicas
            content_length = 400 if (is_youtube_search or is_news_search) else 300

            formatted += f"{i}. **{title}**"

            # Agregar indicador de relevancia alta
            if score > 0.85:
                formatted += " ⭐"

            formatted += f"\n   {content[:content_length]}"

            # Agregar puntos suspensivos solo si el contenido fue truncado
            if len(content) > content_length:
                formatted += "..."

            formatted += f"\n   🔗 {url}\n\n"

        # Agregar estadísticas útiles
        formatted += f"ℹ️ Búsqueda completada en {response.get('response_time', 0):.2f}s"

        # Guardar en caché
        search_cache[cache_key] = (time.time(), formatted)

        return formatted

    except Exception as e:
        error_msg = str(e)
        return f"Error en la búsqueda: {error_msg}. Verifica tu API key de Tavily."


def get_tools():
    """
    Retorna la lista de herramientas disponibles para el agente.
    En LangChain 0.3+, las herramientas decoradas con @tool son compatibles directamente.

    Returns:
        list: Lista de herramientas
    """
    tools = [
        obtener_hora_actual,
        calculadora,
        contar_texto,
    ]

    # Agregar búsqueda si está disponible
    if TAVILY_AVAILABLE:
        tools.append(buscar_en_internet)

    return tools
