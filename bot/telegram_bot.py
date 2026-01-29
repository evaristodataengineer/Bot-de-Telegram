from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from agent.simple_agent import create_simple_agent, get_response, clear_history
from agent.tools import get_tools
import os
import logging
import asyncio
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import MESSAGE_WAIT_TIME

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class TelegramBot:
    def __init__(self):
        """Inicializa el bot de Telegram y el agente simple."""
        self.token = os.getenv("TELEGRAM_BOT_TOKEN")
        if not self.token:
            raise ValueError("TELEGRAM_BOT_TOKEN no está configurado en el archivo .env")

        # Crear el agente simple (sin ReAct)
        # Retorna: (llm_with_tools, tools_dict)
        self.agent, self.tools = create_simple_agent()
        logger.info(f"Agente simple creado exitosamente con {len(self.tools)} herramientas")

        # Diccionario para rastrear mensajes pendientes por usuario
        self.pending_messages = {}
        # Diccionario para rastrear tareas de procesamiento
        self.processing_tasks = {}

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja el comando /start."""
        user = update.effective_user
        await update.message.reply_text(
            f"¡Hola {user.first_name}! 👋\n\n"
            "Soy un agente de IA creado con LangChain.\n"
            "Puedes hablar conmigo y te responderé usando inteligencia artificial.\n\n"
            "Comandos disponibles:\n"
            "/start - Mostrar este mensaje\n"
            "/help - Obtener ayuda\n"
            "/clear - Limpiar historial de conversación\n\n"
            f"💡 Tip: Puedes escribir varios mensajes seguidos.\n"
            f"Esperaré {MESSAGE_WAIT_TIME} segundos después de tu último mensaje antes de responder."
        )

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja el comando /help."""
        await update.message.reply_text(
            "🤖 **Ayuda del Bot**\n\n"
            "Soy un asistente de IA que puede:\n"
            "- Mantener conversaciones naturales\n"
            "- Recordar el contexto de nuestra conversación\n"
            "- Responder preguntas\n"
            "- Ayudarte con diversas tareas\n\n"
            "Simplemente escribe tu pregunta o mensaje y te responderé.",
            parse_mode='Markdown'
        )

    async def clear_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja el comando /clear para limpiar el historial."""
        user_id = update.effective_user.id
        clear_history(user_id)
        await update.message.reply_text(
            "✅ Historial de conversación limpiado.\n"
            "Empecemos una nueva conversación!"
        )

    async def process_accumulated_messages(self, user_id, chat_id, bot):
        """Procesa todos los mensajes acumulados de un usuario después de la espera."""
        # Esperar el tiempo configurado para acumular mensajes
        await asyncio.sleep(MESSAGE_WAIT_TIME)

        if user_id not in self.pending_messages or not self.pending_messages[user_id]:
            return

        # Obtener todos los mensajes acumulados
        messages = self.pending_messages[user_id]
        self.pending_messages[user_id] = []

        # Combinar todos los mensajes en uno
        combined_message = "\n".join(messages)
        logger.info(f"Procesando {len(messages)} mensaje(s) acumulado(s) para usuario {user_id}")

        # Enviar acción de "escribiendo"
        try:
            await bot.send_chat_action(chat_id=chat_id, action="typing")
        except:
            pass

        # Obtener respuesta del agente simple
        response = get_response(self.agent, self.tools, combined_message, user_id)

        # Enviar respuesta
        try:
            await bot.send_message(chat_id=chat_id, text=response)
            logger.info(f"Respuesta enviada (longitud: {len(response)} chars)")
        except Exception as e:
            logger.error(f"Error al enviar respuesta: {e}")

        # Limpiar la tarea de procesamiento
        if user_id in self.processing_tasks:
            del self.processing_tasks[user_id]

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja los mensajes de texto del usuario con espera de acumulación."""
        user_message = update.message.text
        user = update.effective_user
        user_id = user.id
        chat_id = update.message.chat_id

        logger.info(f"Mensaje recibido de {user.first_name} (ID: {user_id}): {user_message}")

        # Inicializar lista de mensajes pendientes si no existe
        if user_id not in self.pending_messages:
            self.pending_messages[user_id] = []

        # Agregar mensaje a la lista de pendientes
        self.pending_messages[user_id].append(user_message)

        # Cancelar tarea de procesamiento anterior si existe
        if user_id in self.processing_tasks:
            self.processing_tasks[user_id].cancel()

        # Crear nueva tarea de procesamiento
        self.processing_tasks[user_id] = asyncio.create_task(
            self.process_accumulated_messages(user_id, chat_id, context.bot)
        )

    def run(self):
        """Inicia el bot de Telegram."""
        logger.info("Iniciando bot de Telegram...")

        # Crear la aplicación
        application = Application.builder().token(self.token).build()

        # Registrar handlers
        application.add_handler(CommandHandler("start", self.start))
        application.add_handler(CommandHandler("help", self.help_command))
        application.add_handler(CommandHandler("clear", self.clear_command))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))

        # Iniciar el bot
        logger.info("Bot iniciado. Presiona Ctrl+C para detener.")
        application.run_polling(allowed_updates=Update.ALL_TYPES)
