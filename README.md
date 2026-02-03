# 🤖 Agente IA con LangChain y Telegram

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5/GPT--4-orange.svg)
![Telegram](https://img.shields.io/badge/Telegram-Bot%20API-blue.svg)

Bot inteligente de Telegram que utiliza **LangChain 0.3+** y **OpenAI** para crear un agente conversacional con capacidades avanzadas: búsqueda en internet, cálculos matemáticos, memoria contextual y procesamiento asíncrono de mensajes.

---

## 📋 Tabla de Contenidos

- [Descripción del Proyecto](#-descripción-del-proyecto)
- [Características Principales](#-características-principales)
- [Arquitectura y Diseño Técnico](#-arquitectura-y-diseño-técnico)
- [Tecnologías Utilizadas](#-tecnologías-utilizadas)
- [Tutorial: Crear Bot de Telegram](#-tutorial-crear-bot-de-telegram)
- [Obtención de API Keys](#-obtención-de-api-keys)
- [Instalación y Configuración](#-instalación-y-configuración)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Uso y Comandos](#-uso-y-comandos)
- [Herramientas Disponibles](#-herramientas-disponibles)
- [Configuración Avanzada](#-configuración-avanzada)
- [Extensibilidad](#-extensibilidad-agregar-nuevas-herramientas)
- [Roadmap](#-roadmap)
- [Troubleshooting](#-troubleshooting)
- [Buenas Prácticas](#-buenas-prácticas-y-seguridad)
- [Autor](#-autor)

---

## 🎯 Descripción del Proyecto

Este proyecto implementa un **agente de IA conversacional** integrado con Telegram, diseñado con arquitectura modular y escalable. El bot es capaz de:

- 💬 Mantener **conversaciones naturales** con memoria contextual por usuario
- 🔍 Realizar **búsquedas en internet** en tiempo real con Tavily AI
- 🧮 Ejecutar **cálculos matemáticos** avanzados
- ⏰ Consultar **fecha y hora** actual
- 📊 Analizar y **contar texto** (palabras y caracteres)
- 🚀 Procesar **múltiples mensajes** de forma asíncrona

### Casos de Uso

- Asistente personal inteligente
- Bot de información actualizada
- Calculadora conversacional
- Base para chatbots empresariales
- Proyecto de portfolio para demostrar habilidades en IA y desarrollo de bots

---

## ✨ Características Principales

### 🎯 Características Técnicas Destacadas

| Característica | Descripción | Beneficio |
|----------------|-------------|-----------|
| **OpenAI Function Calling** | Implementación directa sin ReAct | ⚡ Más rápido y eficiente |
| **Gestión de Estado** | Historial por usuario con límites configurables | 🧠 Memoria contextual optimizada |
| **Procesamiento Asíncrono** | Acumulación de mensajes con `asyncio` | 🔄 Mejor UX para mensajes múltiples |
| **Sistema de Caché** | Caché de 1 hora para búsquedas web | 💰 Reduce costos de API |
| **Multi-usuario** | Aislamiento completo de contexto | 👥 Escalable para múltiples usuarios |
| **Arquitectura Modular** | Separación clara de responsabilidades | 🔧 Fácil de mantener y extender |

### 🛠️ Herramientas Integradas

- ✅ **Calculadora Matemática**: Operaciones básicas y avanzadas (sqrt, pow, sin, cos, log, etc.)
- ✅ **Búsqueda en Internet**: Integración con Tavily AI (motor optimizado para agentes)
- ✅ **Consulta de Fecha/Hora**: Información temporal actualizada
- ✅ **Contador de Texto**: Análisis de palabras y caracteres

---

## 🏗️ Arquitectura y Diseño Técnico

### Diagrama de Arquitectura

```mermaid
graph TB
    User[👤 Usuario Telegram] -->|Mensaje| TBot[🤖 Telegram Bot]
    TBot -->|Acumula mensajes| Queue[📦 Message Queue]
    Queue -->|Después de 6s| Agent[🧠 Simple Agent]
    
    Agent -->|Procesa con| LLM[🎯 OpenAI GPT]
    LLM -->|Function Calling| Tools[🛠️ Tools System]
    
    Tools --> Calc[🧮 Calculadora]
    Tools --> Time[⏰ Hora Actual]
    Tools --> Count[📊 Contador Texto]
    Tools --> Search[🔍 Tavily Search]
    
    Search -->|Caché 1h| Cache[(💾 Cache)]
    
    Agent -->|Respuesta| TBot
    TBot -->|Envía| User
    
    Config[⚙️ Config] -.->|Parámetros| Agent
    Env[🔐 .env] -.->|API Keys| LLM
    Env -.->|API Keys| Search
    
    History[(📚 Historial)] -.->|Por usuario| Agent
    
    style Agent fill:#4CAF50
    style LLM fill:#FF9800
    style Tools fill:#2196F3
    style TBot fill:#00BCD4
```

### Componentes Principales

#### 1. **Agent System** (`agent/simple_agent.py`)
- **Tecnología**: LangChain 0.3+ con OpenAI Function Calling
- **Función**: Orquesta la conversación y decide cuándo usar herramientas
- **Ventajas sobre ReAct**: 
  - ⚡ Más rápido (menos llamadas al LLM)
  - 🎯 Más confiable (usa capacidades nativas de OpenAI)
  - 💰 Más económico (menos tokens consumidos)

#### 2. **Tool System** (`agent/tools.py`)
- **Patrón**: Decorador `@tool` de LangChain
- **Diseño**: Cada herramienta es independiente y reutilizable
- **Extensibilidad**: Agregar nuevas herramientas es trivial

#### 3. **Bot Integration** (`bot/telegram_bot.py`)
- **Framework**: `python-telegram-bot` 20.7 (asíncrono)
- **Características**:
  - Manejo de comandos (`/start`, `/help`, `/clear`)
  - Acumulación de mensajes (espera 6s antes de procesar)
  - Gestión de múltiples usuarios concurrentes
  - Indicador de "escribiendo..." mientras procesa

#### 4. **Configuration Management** (`config.py`)
- **Patrón**: Configuración centralizada
- **Variables ajustables**:
  - Tiempo de espera entre mensajes
  - Límite de historial
  - Modelo de OpenAI
  - Temperatura del modelo

### Flujo de Procesamiento de Mensajes

```mermaid
sequenceDiagram
    participant U as Usuario
    participant TB as Telegram Bot
    participant Q as Queue
    participant A as Agent
    participant LLM as OpenAI
    participant T as Tools
    
    U->>TB: Mensaje 1
    TB->>Q: Agregar a cola
    Note over TB,Q: Inicia timer 6s
    
    U->>TB: Mensaje 2
    TB->>Q: Agregar a cola
    Note over TB,Q: Reinicia timer
    
    Note over Q: Espera 6s sin nuevos mensajes
    
    Q->>A: Combinar mensajes
    A->>LLM: Procesar con contexto
    
    alt Necesita herramienta
        LLM->>A: Function call request
        A->>T: Ejecutar herramienta
        T->>A: Resultado
        A->>LLM: Resultado + contexto
        LLM->>A: Respuesta final
    else No necesita herramienta
        LLM->>A: Respuesta directa
    end
    
    A->>TB: Respuesta
    TB->>U: Enviar mensaje
```

### Decisiones de Diseño

| Decisión | Justificación |
|----------|---------------|
| **OpenAI Function Calling vs ReAct** | Function calling es nativo de OpenAI, más rápido y confiable para casos de uso simples |
| **Acumulación de mensajes** | Permite al usuario escribir varios mensajes seguidos sin interrupciones |
| **Historial limitado** | Evita costos excesivos y mantiene conversaciones relevantes |
| **Caché de búsquedas** | Reduce llamadas a Tavily API y mejora tiempos de respuesta |
| **Separación de módulos** | Facilita testing, mantenimiento y escalabilidad |

---

## 🔧 Tecnologías Utilizadas

### Core Technologies

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.8+ | Lenguaje base del proyecto |
| **LangChain** | 0.3.14 | Framework para desarrollo de agentes IA |
| **LangChain-OpenAI** | 0.2.14 | Integración con modelos OpenAI |
| **LangChain-Core** | 0.3.28 | Componentes core de LangChain |
| **OpenAI GPT** | 3.5-turbo/4 | Modelo de lenguaje para el agente |
| **python-telegram-bot** | 20.7 | API asíncrona de Telegram |
| **Tavily AI** | 0.7.17 | Motor de búsqueda optimizado para agentes |
| **python-dotenv** | 1.0.0 | Gestión de variables de entorno |

### Justificación de Tecnologías

- **LangChain 0.3+**: Framework moderno con soporte nativo para OpenAI Function Calling
- **OpenAI GPT-3.5-turbo**: Balance óptimo entre costo y rendimiento
- **Tavily AI**: Diseñado específicamente para agentes IA (mejor que Google Search para este caso)
- **python-telegram-bot 20.7**: Soporte completo de async/await para mejor rendimiento

---

## 📱 Tutorial: Crear Bot de Telegram

### Paso 1: Abrir Telegram

Si no tienes Telegram instalado:
- 📱 **Móvil**: Descarga desde App Store (iOS) o Google Play (Android)
- 💻 **Desktop**: Descarga desde [telegram.org](https://telegram.org)

### Paso 2: Buscar BotFather

1. Abre Telegram
2. En el buscador, escribe: `@BotFather`
3. Selecciona el bot oficial (tiene verificación azul ✓)

### Paso 3: Crear Nuevo Bot

1. Envía el comando: `/newbot`
2. BotFather te pedirá un **nombre** para tu bot:
   ```
   Ejemplo: Mi Agente IA
   ```
   *(Este es el nombre que verán los usuarios)*

3. Luego te pedirá un **username** (debe terminar en "bot"):
   ```
   Ejemplo: mi_agente_ia_bot
   ```
   *(Debe ser único en todo Telegram)*

### Paso 4: Obtener el Token

¡Felicidades! 🎉 BotFather te enviará un mensaje como este:

```
Done! Congratulations on your new bot.
You will find it at t.me/mi_agente_ia_bot

Use this token to access the HTTP API:
1234567890:ABCdefGHIjklMNOpqrsTUVwxyz-1234567

For a description of the Bot API, see this page:
https://core.telegram.org/bots/api
```

**⚠️ IMPORTANTE**: Copia el token (la línea larga de números y letras). Lo necesitarás en el archivo `.env`.

### Paso 5: Configuración Adicional (Opcional)

#### Agregar Foto de Perfil
```
/setuserpic
```
Luego selecciona tu bot y envía una imagen.

#### Agregar Descripción
```
/setdescription
```
Ejemplo: "Asistente IA con búsqueda en internet y calculadora integrada"

#### Configurar Comandos
```
/setcommands
```
Luego selecciona tu bot y envía:
```
start - Iniciar el bot
help - Obtener ayuda
clear - Limpiar historial
```

### Paso 6: Guardar el Token

Copia el token y guárdalo en el archivo `.env` del proyecto:
```env
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz-1234567
```

---

## 🔑 Obtención de API Keys

### OpenAI API Key

1. **Crear cuenta**: Ve a [platform.openai.com](https://platform.openai.com)
2. **Navegar a API Keys**: Click en tu perfil → "View API Keys"
3. **Crear nueva key**: Click en "Create new secret key"
4. **Copiar key**: ⚠️ Solo se muestra una vez, guárdala inmediatamente
5. **Configurar billing**: Agrega método de pago en "Billing"

**Costos aproximados** (GPT-3.5-turbo):
- Input: $0.0015 por 1K tokens
- Output: $0.002 por 1K tokens
- ~$0.01-0.05 por conversación típica

### Tavily API Key (Opcional)

1. **Registrarse**: Ve a [tavily.com](https://tavily.com)
2. **Plan gratuito**: 1000 búsquedas/mes sin tarjeta de crédito
3. **Obtener API key**: Dashboard → API Keys
4. **Copiar key**: Guardar en archivo `.env`

---

## 📦 Instalación y Configuración

### Requisitos del Sistema

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Conexión a internet
- Cuenta de OpenAI con API key
- Bot de Telegram creado

### Paso 1: Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd Langchain-Agente-Telegram
```

O descarga el proyecto como ZIP y descomprímelo.

### Paso 2: Crear Entorno Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar Dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
# OpenAI API Key (OBLIGATORIO)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Telegram Bot Token (OBLIGATORIO)
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz-1234567

# Tavily API Key (OPCIONAL - para búsquedas en internet)
TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### Paso 5: Verificar Instalación

```bash
python main.py
```

Si todo está correcto, verás:
```
==================================================
🤖 Iniciando Agente IA con LangChain y Telegram
==================================================
INFO - Agente simple creado exitosamente con 4 herramientas
INFO - Bot iniciado. Presiona Ctrl+C para detener.
```

---

## 📁 Estructura del Proyecto

```
Langchain-Agente-Telegram/
│
├── 📄 .env                      # Variables de entorno (API keys) - NO COMPARTIR
├── 📄 .gitignore               # Archivos ignorados por Git
├── 📄 requirements.txt         # Dependencias del proyecto
├── 📄 README.md                # Este archivo
│
├── 📄 main.py                  # 🚀 Punto de entrada principal
│   └── Inicializa el bot y maneja errores globales
│
├── 📄 config.py                # ⚙️ Configuración centralizada
│   ├── MESSAGE_WAIT_TIME       # Tiempo de espera entre mensajes (6s)
│   ├── MAX_CONVERSATION_HISTORY # Límite de historial (10 intercambios)
│   ├── MODEL_NAME              # Modelo de OpenAI (gpt-3.5-turbo)
│   └── MODEL_TEMPERATURE       # Creatividad del modelo (0.7)
│
├── 📁 agent/                   # 🧠 Sistema de Agente IA
│   ├── __init__.py
│   ├── simple_agent.py         # Lógica principal del agente
│   │   ├── create_simple_agent()    # Crea agente con herramientas
│   │   ├── get_response()           # Procesa mensajes y ejecuta tools
│   │   └── clear_history()          # Limpia historial de usuario
│   │
│   └── tools.py                # 🛠️ Herramientas disponibles
│       ├── @tool obtener_hora_actual()
│       ├── @tool calculadora()
│       ├── @tool contar_texto()
│       ├── @tool buscar_en_internet()
│       └── get_tools()              # Retorna lista de herramientas
│
├── 📁 bot/                     # 🤖 Integración con Telegram
│   ├── __init__.py
│   └── telegram_bot.py         # Lógica del bot de Telegram
│       ├── TelegramBot class
│       ├── start()                  # Comando /start
│       ├── help_command()           # Comando /help
│       ├── clear_command()          # Comando /clear
│       ├── handle_message()         # Maneja mensajes de texto
│       ├── process_accumulated_messages() # Procesa cola de mensajes
│       └── run()                    # Inicia el bot
│
└── 📁 __pycache__/             # Archivos compilados de Python (auto-generados)
```

### Flujo de Datos entre Componentes

```mermaid
graph LR
    A[main.py] -->|Inicializa| B[TelegramBot]
    B -->|Crea| C[SimpleAgent]
    C -->|Usa| D[Tools]
    B -->|Lee| E[config.py]
    C -->|Lee| E
    D -->|Lee| F[.env]
    C -->|Lee| F
```

---

## 🚀 Uso y Comandos

### Ejecutar el Bot

```bash
python main.py
```

### Comandos Disponibles

| Comando | Descripción | Ejemplo |
|---------|-------------|---------|
| `/start` | Inicia el bot y muestra mensaje de bienvenida | `/start` |
| `/help` | Muestra información de ayuda | `/help` |
| `/clear` | Limpia el historial de conversación | `/clear` |

### Ejemplos de Conversaciones

#### Ejemplo 1: Búsqueda en Internet
```
Usuario: Busca los mejores canales de YouTube para aprender Python en 2025

Bot: 🔍 Búsqueda: 'mejores canales YouTube Python 2025'

📝 Resumen IA:
Los mejores canales incluyen Corey Schafer, Programming with Mosh, 
Tech With Tim, y freeCodeCamp...

📌 Fuentes encontradas (8 resultados):

1. **Top 10 Python YouTube Channels 2025** ⭐
   Comprehensive guide to the best Python learning channels...
   🔗 https://example.com/...
```

#### Ejemplo 2: Calculadora
```
Usuario: Cuánto es la raíz cuadrada de 144 más 25 al cuadrado?

Bot: Voy a calcular eso para ti:
- √144 = 12
- 25² = 625
- Total: 12 + 625 = 637

El resultado es 637.
```

#### Ejemplo 3: Múltiples Mensajes
```
Usuario: Hola
Usuario: Necesito ayuda con
Usuario: matemáticas avanzadas

[Bot espera 6 segundos]

Bot: ¡Hola! Claro, estaré encantado de ayudarte con matemáticas 
avanzadas. ¿Qué necesitas calcular o entender? Puedo ayudarte con...
```

### Tips de Uso

💡 **Mensajes múltiples**: Puedes escribir varios mensajes seguidos. El bot esperará 6 segundos después de tu último mensaje antes de responder.

💡 **Memoria contextual**: El bot recuerda los últimos 10 intercambios de conversación.

💡 **Búsquedas optimizadas**: Las búsquedas se cachean por 1 hora para respuestas más rápidas.

---

## 🛠️ Herramientas Disponibles

### 1. 🧮 Calculadora

**Descripción**: Evalúa expresiones matemáticas complejas.

**Operaciones soportadas**:
- Básicas: `+`, `-`, `*`, `/`, `**` (potencia)
- Funciones: `sqrt()`, `pow()`, `sin()`, `cos()`, `tan()`, `log()`
- Constantes: `pi`, `e`

**Ejemplos**:
```python
"2 + 2"              # 4
"sqrt(16)"           # 4.0
"pow(2, 8)"          # 256
"sin(pi/2)"          # 1.0
"log(100)"           # 4.605...
```

**Implementación**:
```python
@tool
def calculadora(expression: str) -> str:
    """Calculadora que evalúa expresiones matemáticas."""
    safe_dict = {
        'sqrt': math.sqrt,
        'pow': math.pow,
        # ... más funciones
    }
    result = eval(expression, {"__builtins__": {}}, safe_dict)
    return f"Resultado: {result}"
```

### 2. ⏰ Obtener Hora Actual

**Descripción**: Retorna la fecha y hora actual del sistema.

**Formato**: `DD/MM/YYYY HH:MM:SS`

**Ejemplo de uso**:
```
Usuario: Qué hora es?
Bot: Fecha y hora actual: 30/01/2026 00:03:23
```

### 3. 📊 Contador de Texto

**Descripción**: Analiza texto y cuenta caracteres y palabras.

**Ejemplo**:
```
Usuario: Cuenta las palabras de este texto: "Hola mundo desde Python"
Bot: El texto tiene 27 caracteres y 4 palabras.
```

### 4. 🔍 Búsqueda en Internet (Tavily AI)

**Descripción**: Busca información actualizada en internet usando Tavily AI, un motor optimizado para agentes.

**Características**:
- ✅ Resultados optimizados para IA
- ✅ Resumen automático generado por IA
- ✅ Hasta 10 resultados relevantes
- ✅ Caché de 1 hora (reduce costos)
- ✅ Detección automática de tipo de búsqueda (YouTube, noticias, general)

**Búsquedas especiales**:
- **YouTube**: Detecta palabras clave como "youtube", "canal", "video"
- **Noticias**: Detecta "noticias", "news", "últimas"

**Ejemplo de resultado**:
```
🔍 Búsqueda: 'mejores prácticas Python 2025'

📝 Resumen IA:
Las mejores prácticas incluyen usar type hints, seguir PEP 8...

📌 Fuentes encontradas (8 resultados):

1. **Python Best Practices 2025** ⭐
   Comprehensive guide covering modern Python development...
   🔗 https://example.com/python-best-practices

ℹ️ Búsqueda completada en 1.23s
```

**Caché**: Si haces la misma búsqueda dentro de 1 hora, obtendrás el resultado cacheado instantáneamente.

---

## ⚙️ Configuración Avanzada

Edita `config.py` para personalizar el comportamiento del bot:

### Parámetros Disponibles

```python
# Tiempo de espera antes de procesar mensajes acumulados
MESSAGE_WAIT_TIME = 6  # segundos

# Límite de mensajes en el historial
MAX_CONVERSATION_HISTORY = 10  # intercambios (20 mensajes totales)

# Modelo de OpenAI a utilizar
MODEL_NAME = "gpt-3.5-turbo"  # Opciones: gpt-3.5-turbo, gpt-4, gpt-4-turbo

# Temperatura del modelo (creatividad)
MODEL_TEMPERATURE = 0.7  # Rango: 0.0 (determinista) a 1.0 (creativo)
```

### Recomendaciones según Caso de Uso

#### Bot de Soporte Técnico
```python
MESSAGE_WAIT_TIME = 3           # Respuesta más rápida
MAX_CONVERSATION_HISTORY = 15   # Más contexto
MODEL_TEMPERATURE = 0.3         # Más preciso y determinista
```

#### Bot Creativo/Conversacional
```python
MESSAGE_WAIT_TIME = 8           # Permite mensajes largos
MAX_CONVERSATION_HISTORY = 8    # Contexto moderado
MODEL_TEMPERATURE = 0.9         # Más creativo
```

#### Bot Económico
```python
MESSAGE_WAIT_TIME = 6
MAX_CONVERSATION_HISTORY = 5    # Menos tokens = menos costo
MODEL_NAME = "gpt-3.5-turbo"    # Modelo más económico
```

### Impacto de Parámetros

| Parámetro | ↑ Aumentar | ↓ Disminuir |
|-----------|------------|-------------|
| `MESSAGE_WAIT_TIME` | Más tiempo para escribir | Respuestas más rápidas |
| `MAX_CONVERSATION_HISTORY` | Más contexto, más costo | Menos costo, menos memoria |
| `MODEL_TEMPERATURE` | Más creativo, menos predecible | Más preciso, más determinista |

---

## 🔌 Extensibilidad: Agregar Nuevas Herramientas

### Guía Paso a Paso

#### 1. Editar `agent/tools.py`

Agrega tu nueva herramienta usando el decorador `@tool`:

```python
@tool
def mi_nueva_herramienta(parametro: str) -> str:
    """
    Descripción clara de lo que hace la herramienta.
    Esta descripción es usada por el LLM para decidir cuándo usar la herramienta.
    
    Args:
        parametro: Descripción del parámetro
        
    Returns:
        str: Descripción del resultado
    """
    # Tu lógica aquí
    resultado = f"Procesado: {parametro}"
    return resultado
```

#### 2. Registrar la Herramienta

En la función `get_tools()` de `agent/tools.py`:

```python
def get_tools():
    tools = [
        obtener_hora_actual,
        calculadora,
        contar_texto,
        mi_nueva_herramienta,  # ← Agregar aquí
    ]
    
    if TAVILY_AVAILABLE:
        tools.append(buscar_en_internet)
    
    return tools
```

#### 3. Reiniciar el Bot

```bash
python main.py
```

### Ejemplo Completo: Herramienta de Traducción

```python
@tool
def traducir_texto(texto: str, idioma_destino: str = "inglés") -> str:
    """
    Traduce texto a otro idioma usando OpenAI.
    Úsala cuando el usuario pida traducir algo.
    
    Args:
        texto: El texto a traducir
        idioma_destino: Idioma al que traducir (por defecto: inglés)
        
    Returns:
        str: Texto traducido
    """
    from langchain_openai import ChatOpenAI
    import os
    
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    prompt = f"Traduce el siguiente texto a {idioma_destino}: {texto}"
    respuesta = llm.invoke(prompt)
    
    return respuesta.content
```

### Mejores Prácticas para Herramientas

✅ **DO**:
- Escribe descripciones claras y específicas
- Usa type hints en los parámetros
- Maneja errores con try/except
- Retorna siempre strings
- Documenta parámetros y retorno

❌ **DON'T**:
- No uses herramientas para tareas que el LLM puede hacer directamente
- No hagas herramientas demasiado complejas (divide en varias)
- No olvides agregar la herramienta a `get_tools()`

### Ideas de Herramientas Adicionales

- 🌤️ **Clima**: Consultar el clima actual (API OpenWeatherMap)
- 💱 **Conversor de Moneda**: Convertir entre divisas (API ExchangeRate)
- 📰 **Noticias**: Obtener noticias recientes (API NewsAPI)
- 🖼️ **Generador de Imágenes**: Crear imágenes con DALL-E
- 📧 **Enviar Email**: Enviar correos (SMTP)
- 🗄️ **Base de Datos**: Consultar información almacenada

---

## 🗺️ Roadmap

### ✅ Funcionalidades Implementadas

- [x] Agente simple con OpenAI Function Calling
- [x] Memoria de conversación por usuario
- [x] Soporte para múltiples mensajes consecutivos
- [x] Soporte para múltiples usuarios simultáneos
- [x] Calculadora matemática avanzada
- [x] Consulta de fecha y hora
- [x] Contador de texto
- [x] Búsqueda en internet con Tavily AI
- [x] Sistema de caché para búsquedas (1 hora)
- [x] Configuración centralizada
- [x] Manejo robusto de errores

### 🚧 Próximas Funcionalidades (Prioridad Alta)

- [ ] **Memoria Persistente**: Guardar conversaciones en base de datos (SQLite/PostgreSQL)
- [ ] **Generación de Imágenes**: Integración con DALL-E 3
- [ ] **Rate Limiting**: Límites de uso por usuario
- [ ] **Analytics Dashboard**: Estadísticas de uso del bot

### 💡 Ideas Futuras (Prioridad Media)

- [ ] Soporte para archivos y documentos (PDF, DOCX)
- [ ] Integración con APIs externas (clima, noticias, etc.)
- [ ] Sistema de plugins para herramientas
- [ ] Modo de depuración con logs detallados
- [ ] Interfaz web para administración
- [ ] Soporte multiidioma
- [ ] Comandos personalizados por usuario

### 🎯 Mejoras de Arquitectura

- [ ] Tests unitarios y de integración
- [ ] CI/CD con GitHub Actions
- [ ] Dockerización del proyecto
- [ ] Documentación con Sphinx
- [ ] Métricas de rendimiento

---

## 🔧 Troubleshooting

### Problemas Comunes

#### ❌ Error: "TELEGRAM_BOT_TOKEN no está configurado"

**Causa**: El archivo `.env` no existe o no tiene el token.

**Solución**:
1. Verifica que existe el archivo `.env` en la raíz del proyecto
2. Asegúrate de que contiene: `TELEGRAM_BOT_TOKEN=tu_token_aquí`
3. Reinicia el bot

#### ❌ Error: "Invalid token"

**Causa**: El token de Telegram es incorrecto.

**Solución**:
1. Ve a @BotFather en Telegram
2. Envía `/mybots`
3. Selecciona tu bot → API Token
4. Copia el token correcto al archivo `.env`

#### ❌ Error: "OpenAI API key not found"

**Causa**: La API key de OpenAI no está configurada.

**Solución**:
1. Obtén tu API key en [platform.openai.com](https://platform.openai.com)
2. Agrégala al archivo `.env`: `OPENAI_API_KEY=sk-...`

#### ❌ Error: "Rate limit exceeded"

**Causa**: Has excedido el límite de llamadas a la API de OpenAI.

**Solución**:
1. Espera unos minutos antes de volver a usar el bot
2. Considera reducir `MAX_CONVERSATION_HISTORY` en `config.py`
3. Verifica tu plan en OpenAI (puede necesitar upgrade)

#### ❌ La búsqueda en internet no funciona

**Causa**: Tavily API key no configurada o inválida.

**Solución**:
1. Verifica que `TAVILY_API_KEY` está en `.env`
2. Prueba la búsqueda con: `python test_tavily.py`
3. Si no tienes API key, obtén una gratis en [tavily.com](https://tavily.com)

#### ❌ El bot no responde

**Posibles causas**:
1. **Bot no iniciado**: Verifica que `python main.py` está corriendo
2. **Error en el código**: Revisa la consola para ver errores
3. **Problema de red**: Verifica tu conexión a internet
4. **Bot bloqueado**: Asegúrate de haber iniciado conversación con `/start`

---

## 🔒 Buenas Prácticas y Seguridad

### Seguridad de API Keys

⚠️ **NUNCA** compartas tu archivo `.env` o subas tus API keys a GitHub.

✅ **Buenas prácticas**:
```bash
# El .gitignore ya incluye .env, pero verifica:
git status  # .env NO debe aparecer aquí
```

### Gestión de Costos

#### Monitorear Uso de OpenAI

1. Ve a [platform.openai.com/usage](https://platform.openai.com/usage)
2. Configura límites de gasto en "Billing → Usage limits"
3. Activa alertas de email

#### Reducir Costos

```python
# En config.py:
MAX_CONVERSATION_HISTORY = 5    # Menos tokens por conversación
MODEL_NAME = "gpt-3.5-turbo"    # Modelo más económico
```

### Límites de Rate

| API | Límite Gratuito | Recomendación |
|-----|-----------------|---------------|
| OpenAI | Según plan | Configurar límites de gasto |
| Tavily | 1000 búsquedas/mes | Usar caché (ya implementado) |
| Telegram | Sin límite | Implementar rate limiting por usuario |

### Privacidad de Usuarios

⚠️ **Consideraciones**:
- El historial se guarda en memoria (se pierde al reiniciar)
- Para producción, considera encriptar datos sensibles
- Cumple con GDPR si tienes usuarios europeos

---

## 👨‍💻 Autor

**Evaristo Sandoval Gil** - Desarrollador de IA y Agentes Inteligentes

### Sobre este Proyecto

Este proyecto fue desarrollado como parte de mi aprendizaje en:
- 🤖 Desarrollo de agentes de IA con LangChain
- 🔧 Integración de APIs (OpenAI, Telegram, Tavily)
- 🏗️ Arquitectura de software modular y escalable
- ⚡ Programación asíncrona en Python
- 🛠️ Diseño de sistemas extensibles

### Habilidades Demostradas

- ✅ **LangChain 0.3+**: Implementación de agentes con function calling
- ✅ **OpenAI API**: Integración y optimización de modelos de lenguaje
- ✅ **Python Async**: Manejo de operaciones asíncronas con asyncio
- ✅ **Telegram Bot API**: Desarrollo de bots conversacionales
- ✅ **Arquitectura Modular**: Separación de responsabilidades y código limpio
- ✅ **Gestión de Estado**: Implementación de memoria contextual
- ✅ **Optimización**: Sistema de caché y reducción de costos
- ✅ **Extensibilidad**: Diseño de sistemas fáciles de extender

### Propósito

Este proyecto forma parte de mi portfolio profesional para demostrar competencias en:
- Desarrollo de aplicaciones de IA
- Integración de servicios externos
- Diseño de arquitecturas escalables
- Buenas prácticas de desarrollo

---

## 📄 Licencia

Este proyecto es de código abierto y está disponible para fines educativos y de portfolio.

---

## 🙏 Reconocimientos

- **LangChain**: Framework excepcional para desarrollo de agentes IA
- **OpenAI**: Por sus modelos de lenguaje de vanguardia
- **Tavily AI**: Motor de búsqueda optimizado para agentes
- **Telegram**: Por su excelente Bot API

---

<div align="center">

**⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub ⭐**

Desarrollado con ❤️ y ☕ por Andrea

</div>
