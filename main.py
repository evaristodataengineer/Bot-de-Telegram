from dotenv import load_dotenv
from bot import TelegramBot
import logging

# Cargar variables de entorno
load_dotenv()

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def main():
    """Punto de entrada principal del bot."""
    try:
        print("=" * 50)
        print("🤖 Iniciando Agente IA con LangChain y Telegram")
        print("=" * 50)

        # Crear e iniciar el bot
        bot = TelegramBot()
        bot.run()

    except ValueError as e:
        print(f"\n❌ Error de configuración: {e}")
        print("\nAsegúrate de:")
        print("1. Crear un bot con @BotFather en Telegram")
        print("2. Agregar el token en el archivo .env")
        print("3. Tener tu OPENAI_API_KEY configurada\n")

    except KeyboardInterrupt:
        print("\n\n👋 Bot detenido por el usuario")

    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        logging.exception("Error inesperado")

if __name__ == "__main__":
    main()
