# Configuración del bot

# Tiempo de espera (en segundos) antes de procesar mensajes acumulados
# El bot esperará este tiempo después del último mensaje antes de responder
# Esto permite que el usuario escriba varios mensajes seguidos
# Rango recomendado: 5-8 segundos (balance entre UX y funcionalidad multi-mensaje)
MESSAGE_WAIT_TIME = 6

# Límite de mensajes en el historial de conversación
# Número máximo de intercambios (pregunta-respuesta) que se guardarán por usuario
# Nota: Cada intercambio = 2 mensajes (usuario + asistente)
MAX_CONVERSATION_HISTORY = 10  # 10 intercambios = 20 mensajes totales

# Configuración del modelo
MODEL_NAME = "gpt-3.5-turbo"  # Opciones: "gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"
MODEL_TEMPERATURE = 0.7  # Rango: 0.0 (determinista) a 1.0 (creativo)
