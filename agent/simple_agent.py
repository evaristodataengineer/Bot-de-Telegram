"""
Agente simple optimizado para chatbots conversacionales.
Usa tool-calling directo con OpenAI function calling.
Refactorizado para LangChain 0.3+ (2025)
"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage
from langchain_core.tools import Tool
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import MODEL_NAME, MODEL_TEMPERATURE, MAX_CONVERSATION_HISTORY
from agent.tools import get_tools

# Diccionario para almacenar el historial de conversación por usuario
conversation_history = {}

def create_simple_agent():
    """
    Crea un agente simple optimizado para conversación.
    Usa OpenAI function calling nativo (más rápido y confiable).

    Returns:
        tuple: (llm_with_tools, tools_dict)
    """

    # Inicializar el modelo de OpenAI
    llm = ChatOpenAI(
        temperature=MODEL_TEMPERATURE,
        model=MODEL_NAME,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    # Obtener herramientas (ya son objetos @tool compatibles)
    tools = get_tools()

    # Crear diccionario de herramientas para acceso rápido
    # Las herramientas decoradas con @tool tienen atributo .name
    tools_dict = {tool.name: tool for tool in tools}

    # Bind tools al modelo (función nativa de OpenAI)
    llm_with_tools = llm.bind_tools(tools)

    return llm_with_tools, tools_dict


def get_response(llm_with_tools, tools_dict, user_message, user_id):
    """
    Obtiene una respuesta del agente simple.
    Maneja tool calling automáticamente.

    Args:
        llm_with_tools: Modelo con herramientas vinculadas
        tools_dict: Diccionario de herramientas {name: tool}
        user_message: El mensaje del usuario
        user_id: ID único del usuario

    Returns:
        str: Respuesta del agente
    """
    try:
        # Inicializar historial para nuevo usuario
        if user_id not in conversation_history:
            conversation_history[user_id] = []

        # Construir contexto de conversación
        messages = [
            SystemMessage(content="""Eres un asistente experto y detallado que SIEMPRE responde en español.

Características importantes:
- Sé conversacional y natural
- Da respuestas completas y detalladas (3-4 puntos específicos cuando sea relevante)
- Usa las herramientas disponibles cuando sea necesario:
  * Para búsquedas, recomendaciones, recursos actualizados → usa buscar_en_internet
  * Para cálculos matemáticos → usa calculadora
  * Para fecha/hora → usa obtener_hora_actual
  * Para contar texto → usa contar_texto

IMPORTANTE al usar herramientas:
- Toma TODA la información relevante de los resultados
- Presenta la información de forma organizada y detallada
- Incluye nombres, descripciones y enlaces cuando estén disponibles
- No menciones que estás usando herramientas, solo presenta los resultados

Formato de respuestas:
- Usa listas numeradas o viñetas cuando sea apropiado
- Usa **negrita** para títulos y conceptos importantes
- Incluye enlaces cuando estén disponibles
- Usa emojis ocasionalmente para mejor legibilidad (sin abusar)
- Mantén un tono amigable y profesional""")
        ]

        # Agregar historial reciente (últimos 6 mensajes = 3 intercambios)
        for msg in conversation_history[user_id][-6:]:
            messages.append(msg)

        # Agregar mensaje actual del usuario
        messages.append(HumanMessage(content=user_message))

        # Primera llamada al modelo
        response = llm_with_tools.invoke(messages)

        # Verificar si el modelo quiere usar herramientas
        # En LangChain 0.3+, tool_calls es un atributo directo de AIMessage
        tool_calls = response.tool_calls if hasattr(response, 'tool_calls') else []

        if tool_calls:
            # El modelo quiere usar herramientas
            messages.append(response)  # Agregar la respuesta del modelo con tool_calls

            # Ejecutar cada herramienta solicitada
            for tool_call in tool_calls:
                # En LangChain 0.3+, tool_call es un dict con 'name', 'args', 'id', 'type'
                tool_name = tool_call['name']
                tool_args = tool_call['args']  # Ya es un dict, no string
                tool_id = tool_call['id']

                # Ejecutar la herramienta
                if tool_name in tools_dict:
                    tool = tools_dict[tool_name]

                    try:
                        # Las herramientas @tool se invocan directamente con los kwargs
                        result = tool.invoke(tool_args)
                    except Exception as e:
                        result = f"Error ejecutando herramienta: {str(e)}"
                        import traceback
                        print(f"Error detallado: {traceback.format_exc()}")

                    # Agregar resultado como ToolMessage
                    messages.append(
                        ToolMessage(
                            content=str(result),
                            tool_call_id=tool_id
                        )
                    )

            # Segunda llamada al modelo con los resultados de las herramientas
            # Esta vez sin bind_tools para que genere una respuesta final
            llm_plain = ChatOpenAI(
                temperature=MODEL_TEMPERATURE,
                model=MODEL_NAME,
                openai_api_key=os.getenv("OPENAI_API_KEY")
            )

            final_response = llm_plain.invoke(messages)
            answer = final_response.content

        else:
            # No necesita herramientas, usar respuesta directa
            answer = response.content

        # Guardar en historial
        conversation_history[user_id].append(HumanMessage(content=user_message))
        conversation_history[user_id].append(AIMessage(content=answer))

        # Limitar historial (cada entrada son 2 mensajes: usuario + asistente)
        max_messages = MAX_CONVERSATION_HISTORY * 2
        if len(conversation_history[user_id]) > max_messages:
            conversation_history[user_id] = conversation_history[user_id][-max_messages:]

        return answer

    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error en get_response: {error_details}")
        return f"Lo siento, ocurrió un error al procesar tu mensaje: {str(e)}"


def clear_history(user_id):
    """
    Limpia el historial de conversación de un usuario.

    Args:
        user_id: ID del usuario

    Returns:
        bool: True si se limpió, False si no existía
    """
    if user_id in conversation_history:
        conversation_history[user_id] = []
        return True
    return False
