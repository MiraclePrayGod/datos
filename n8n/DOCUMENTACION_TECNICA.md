# 🚀 Sistema WhatsApp Ventas Orbit Store
## 📋 Documentación Técnica Completa

<div align="center">

![n8n](https://img.shields.io/badge/n8n-Workflow%20Automation-blue?style=for-the-badge&logo=n8n)
![WhatsApp](https://img.shields.io/badge/WhatsApp-Business%20API-25D366?style=for-the-badge&logo=whatsapp)
![AI](https://img.shields.io/badge/AI-Groq%20GPT-purple?style=for-the-badge)
![Google](https://img.shields.io/badge/Google-Sheets%20%7C%20Gmail-4285F4?style=for-the-badge&logo=google)

**Sistema Automatizado de Ventas y Atención al Cliente**  
*Versión 3a778dc3-a446-4490-8303-95ec0bfb6703*

</div>

---

## 📑 Tabla de Contenidos

| Sección | Descripción |
|---------|-------------|
| 🏗️ [Arquitectura del Sistema](#-arquitectura-del-sistema) | Estructura general y módulos |
| 🔧 [Componentes Principales](#-componentes-principales) | Nodos y funcionalidades clave |
| ⚡ [Flujos de Trabajo](#-flujos-de-trabajo) | Procesamiento de mensajes y respuestas |
| 🔌 [Integraciones y APIs](#-integraciones-y-apis) | Servicios externos y conexiones |
| ⚙️ [Configuración Técnica](#️-configuración-técnica) | Variables y configuración del sistema |
| 📊 [Especificaciones de Nodos](#-especificaciones-de-nodos) | Detalles técnicos de cada componente |
| 💾 [Manejo de Datos](#-manejo-de-datos) | Estructuras y almacenamiento |
| 📈 [Sistema de Reportes](#-sistema-de-reportes) | Métricas y análisis automático |
| 🔒 [Consideraciones de Seguridad](#-consideraciones-de-seguridad) | Seguridad y recomendaciones |
| 🚀 [Configuración de Despliegue](#-configuración-de-despliegue) | Instalación y monitoreo |

---

## 🎯 Información General

<div align="center">

### 🎮 Orbit Store - Sistema de Ventas Automatizado
*Tienda especializada en productos gamer con atención al cliente 24/7*

</div>

### 📋 Propósito
Sistema automatizado de atención al cliente y ventas para WhatsApp Business de **Orbit Store**, una tienda especializada en productos gamer que ofrece:
- 🖱️ **Mouses gaming** con tecnología LED
- 🪑 **Mesas gamer** ergonómicas y funcionales  
- 🎧 **Audífonos gaming** de alta calidad
- 💺 **Sillas gaming** con soporte lumbar
- 🛠️ **Servicios de software** y licencias

### 🛠️ Stack Tecnológico

| Tecnología | Propósito | Estado |
|------------|-----------|--------|
| 🟦 **n8n** | Workflow Automation | ✅ Activo |
| 🤖 **Groq AI** | Procesamiento de lenguaje natural | ✅ Activo |
| 📱 **WhatsApp Business API** | Comunicación con clientes | ✅ Activo |
| 🎵 **FastAPI + Python** | Procesamiento de audio (STT/TTS) | ✅ Activo |
| 📊 **Google Sheets** | Almacenamiento de datos | ✅ Activo |
| 📧 **Gmail** | Notificaciones y reportes | ✅ Activo |

### ⚙️ Configuración del Sistema

```yaml
Zona Horaria: America/Lima
Idioma: Español (Perú)
Estado: Inactivo (active: false)
Versión: 3a778dc3-a446-4490-8303-95ec0bfb6703
Nodos: 35
Conexiones: 67
Memorias: 5 sistemas contextuales
```

---

## 🏗️ Arquitectura del Sistema

### 📊 Estructura General

<div align="center">

```mermaid
graph TD
    A[📱 WhatsApp Webhook] --> B[🔍 Filtro de Mensajes]
    B --> C[🎵 Audio/Texto Switch]
    C --> D[🧠 IA Clasificación]
    D --> E[⚡ Switch de Rutas]
    E --> F[💬 Generación Respuesta]
    F --> G[📤 Envío WhatsApp]
    A --> H[📊 Google Sheets]
    H --> I[📈 Reportes Semanales]
    I --> J[📧 Gmail Notificaciones]
```

</div>

### 🧩 Módulos del Sistema

| Módulo | Nodos | Función Principal |
|--------|-------|-------------------|
| 🚪 **Entrada** | 2 | Webhook WhatsApp + Filtro |
| 🔄 **Procesamiento** | 8 | Audio/Texto + Código JavaScript |
| 🤖 **IA** | 4 | Clasificación + Generación + Memoria |
| 📤 **Respuesta** | 6 | Envío de mensajes + Imágenes |
| 💾 **Almacenamiento** | 2 | Google Sheets + Datos |
| 📊 **Reportes** | 8 | Análisis + Gráficos + Email |

### 🔄 Flujo Principal

```bash
📱 WhatsApp Webhook 
    ↓
🔍 Filtro (from_me = false)
    ↓
🎵 Detección Audio/Texto
    ↓
🧠 IA Clasificación (7 categorías)
    ↓
⚡ Switch de Rutas
    ↓
💬 Generación de Respuesta
    ↓
📤 Envío a WhatsApp
    ↓
💾 Almacenamiento en Google Sheets
```

---

## 🔧 Componentes Principales

### 🚪 1. Punto de Entrada - Webhook WhatsApp

<div align="center">

| Propiedad | Valor |
|-----------|-------|
| **Nodo** | `WHATSAPP` |
| **ID** | `f7f7302e-6111-4926-b552-920aa29869cb` |
| **Tipo** | `n8n-nodes-base.webhook` |
| **Método** | `POST` |
| **Ruta** | `/whatsapp` |
| **Webhook ID** | `be54a501-5cad-4d1f-b835-70ba8c6c0a9c` |

</div>

### 🔍 2. Filtro de Mensajes

```yaml
Nodo: If
ID: ff0e53a9-d74e-4ad6-a879-5bf3753a0f0e
Condición: from_me = false
Propósito: Procesar solo mensajes entrantes
Tipo: n8n-nodes-base.if
```

### 🎵 3. Procesamiento Multimedia

<div align="center">

| Propiedad | Valor |
|-----------|-------|
| **Nodo** | `Audio/text` |
| **ID** | `0b05427c-3260-4a26-a76c-dd0ea5955202` |
| **Tipo** | `Switch` |
| **Salidas** | `Texto`, `Audio` |
| **Detección** | `text.body` y `voice.id` |

</div>

---

## ⚡ Flujos de Trabajo

### 📝 Flujo 1: Procesamiento de Mensajes de Texto

<div align="center">

```mermaid
graph LR
    A[📝 Captura Texto] --> B[🔧 Code]
    B --> C[🧠 IA INTENCIÓN CLIENTE]
    C --> D[⚡ Switch1]
    D --> E[💬 Respuesta]
```

</div>

| Paso | Nodo | Función | Detalles |
|------|------|---------|----------|
| 1️⃣ | `Captura Texto` | Extracción | `$json.body.messages[0].text.body` |
| 2️⃣ | `Code` | Procesamiento | JavaScript personalizado |
| 3️⃣ | `IA INTENCIÓN CLIENTE` | Clasificación | Groq gpt-oss-20b |
| 4️⃣ | `Switch1` | Enrutamiento | 7 categorías diferentes |

### 🎵 Flujo 2: Procesamiento de Audio

<div align="center">

```mermaid
graph LR
    A[🎵 Capturar Audio] --> B[🌐 HTTP Request]
    B --> C[📝 Transcripción]
    C --> D[🔄 Procesamiento Texto]
```

</div>

```yaml
Captura de Audio:
  URL: $json.body.messages[0].voice.link
  Método: GET

Transcripción (FastAPI + ngrok):
  Endpoint: [ngrok-url]/procesar_audio/
  Método: POST multipart-form-data
  Tecnología: Google Speech Recognition
  Continúa: Como mensaje de texto
```

### 💬 Flujo 3: Generación de Respuestas

#### 🛍️ Para Productos (Mouse/Mesa)

<div align="center">

```mermaid
graph TD
    A[📝 Edit Fields] --> B[🗺️ Code1]
    B --> C[👋 SALUDO INICIAL]
    C --> D[📤 Saludo Whatsapp]
```

</div>

| Paso | Nodo | Función | Modelo |
|------|------|---------|--------|
| 1️⃣ | `Edit Fields` | Configuración | `nombre_producto`, `CHAT_ID` |
| 2️⃣ | `Code1` | Mapeo | JavaScript + URLs de imágenes |
| 3️⃣ | `SALUDO INICIAL` | Saludo | Groq gpt-oss-120b |
| 4️⃣ | `Saludo Whatsapp` | Envío | whapi.cloud/messages/text |

#### 💭 Para Conversación General

<div align="center">

```mermaid
graph TD
    A[🤖 AI CONVERSACIÓN] --> B[⏱️ Edit Fields1]
    B --> C[📤 Continuar Conversación]
```

</div>

```yaml
AI CONVERSACIÓN:
  Modelo: Groq gpt-oss-20b
  Memoria: Simple Memory3

Cálculo de Delay:
  Fórmula: ($json.output.length + 40) * 5

Envío:
  API: whapi.cloud/messages/text
  Delay: Dinámico basado en longitud
```

---

## 🔌 Integraciones y APIs

### 📱 1. WhatsApp Business API (whapi.cloud)

<div align="center">

| Endpoint | Método | Estado | Propósito |
|----------|--------|--------|-----------|
| `/messages/text` | POST | ✅ Activo | Envío de mensajes de texto |
| `/messages/image` | POST | ❌ Deshabilitado | Envío de imágenes |
| `/messages/voice` | POST | ✅ Activo | Envío de mensajes de voz |

</div>

```json
{
  "Authorization": "kIWtvu4IOqN2brZtXONMj7NICY9WaTdB",
  "Content-Type": "application/json",
  "Accept": "application/json"
}
```

### 🤖 2. Groq AI Platform

<div align="center">

| Modelo | Propósito | Estado |
|--------|-----------|--------|
| `gpt-oss-20b` | Clasificación y conversación | ✅ Activo |
| `gpt-oss-120b` | Saludos y reportes | ✅ Activo |

</div>

```yaml
Credenciales:
  Account: "Groq account 2"
  ID: x7EYbgCImDktQaQR
```

### 📊 3. Google Sheets

<div align="center">

| Propiedad | Valor |
|-----------|-------|
| **Documento** | `n8nConversation` |
| **ID** | `1yknZmtty_YRrZn-8BztjsRABkUZogLFHTdcGys5hnyg` |
| **Operaciones** | Append/Update + Get rows |

</div>

### 📧 4. Gmail

```yaml
Destinatario: reginaldomayhuire@upeu.edu.pe
Asunto: "Reporte Semanal"
Formato: HTML con gráficos embebidos
```

### 🎵 5. Servicio de Audio Propio (FastAPI + ngrok)

<div align="center">

| Servicio | Endpoint | Tecnología | Propósito |
|----------|----------|------------|-----------|
| **Transcripción** | `/procesar_audio/` | FastAPI + Google STT | Audio → Texto |
| **Síntesis** | `/texto_a_audio/` | FastAPI + gTTS | Texto → Audio |

</div>

#### 🔧 **Stack del Servicio de Audio**

```yaml
Backend: FastAPI (Python 3.10)
STT: Google Speech Recognition
TTS: Google Text-to-Speech (gTTS)
Audio Processing: pydub + FFmpeg
Exposición: ngrok (URL temporal)
Puerto Local: 8000
```

#### 📋 **Endpoints del Servicio**

```python
# Transcripción de Audio
POST /procesar_audio/
Content-Type: multipart/form-data
Input: audio_file (UploadFile)
Output: JSON con texto_transcrito

# Síntesis de Voz  
POST /texto_a_audio/
Content-Type: application/json
Input: {"texto": "string", "idioma": "es"}
Output: MP3 stream
```

---

## ⚙️ Configuración Técnica

### 🔐 Variables de Entorno Requeridas

<div align="center">

```bash
# WhatsApp API
WHATSAPP_API_TOKEN=kIWtvu4IOqN2brZtXONMj7NICY9WaTdB

# Groq AI
GROQ_API_KEY=[Configurado en credenciales n8n]

# Google Sheets
GOOGLE_SHEETS_CREDENTIALS=[OAuth2 configurado]

# Gmail
GMAIL_CREDENTIALS=[OAuth2 configurado]

# Servicio de Audio (FastAPI)
AUDIO_SERVICE_URL=[URL de ngrok temporal]
AUDIO_SERVICE_PORT=8000
```

</div>

### 🧠 Configuración de Memoria

<div align="center">

| Memoria | Contexto | Ventanas | Propósito |
|---------|----------|----------|-----------|
| **Simple Memory2** | Saludos | 10 | Contexto de presentaciones |
| **Simple Memory3** | Conversación | 10 | Contexto de chat |
| **Simple Memory4** | Reportes | 10 | Datos para análisis |
| **Simple Memory5** | Clasificación | 10 | Contexto de intenciones |

</div>

### ⏰ Configuración de Horarios

```yaml
Reportes Semanales:
  Día: Miércoles
  Hora: 20:35
  Estado: Deshabilitado
  Zona Horaria: America/Lima
```

---

## 📊 Especificaciones de Nodos

### 🤖 Nodos de IA (LangChain)

<div align="center">

| Nodo | Modelo | Propósito | Memoria |
|------|--------|-----------|---------|
| 🧠 **IA INTENCIÓN CLIENTE** | `gpt-oss-20b` | Clasificación | Simple Memory5 |
| 👋 **SALUDO INICIAL** | `gpt-oss-120b` | Saludos | Simple Memory2 |
| 💬 **AI CONVERSACIÓN** | `gpt-oss-20b` | Respuestas | Simple Memory3 |
| 📈 **ReportesSemanales** | `gpt-oss-120b` | Análisis | Simple Memory4 |

</div>

### 🔧 Nodos de Procesamiento

<div align="center">

| Nodo | Tipo | Función | Estado |
|------|------|---------|--------|
| 🔧 **Code** | JavaScript | Extracción de texto | ✅ Activo |
| 🗺️ **Code1** | JavaScript | Mapeo de productos | ✅ Activo |
| 🧹 **clean data** | JavaScript | Limpieza de datos | ✅ Activo |
| ✍️ **write message** | JavaScript | Generación de mensajes | ✅ Activo |
| 🌐 **write html** | JavaScript | Generación de HTML | ✅ Activo |

</div>

### 💾 Nodos de Almacenamiento

<div align="center">

| Nodo | Servicio | Operación | Estado |
|------|----------|-----------|--------|
| 📝 **Append or update row** | Google Sheets | Escritura | ✅ Activo |
| 📖 **Get row(s) in sheet** | Google Sheets | Lectura | ✅ Activo |

</div>

---

## 💾 Manejo de Datos

### 📱 Estructura de Datos de WhatsApp

<div align="center">

```json
{
  "body": {
    "messages": [{
      "id": "string",
      "chat_id": "string", 
      "from": "string",
      "from_name": "string",
      "from_me": "boolean",
      "type": "string",
      "text": {
        "body": "string"
      },
      "voice": {
        "id": "string",
        "link": "string"
      },
      "timestamp": "number",
      "source": "string",
      "device_id": "string"
    }],
    "channel_id": "string",
    "event": {
      "type": "string",
      "event": "string"
    }
  }
}
```

</div>

### 📊 Campos Almacenados en Google Sheets

<div align="center">

| Categoría | Campos |
|-----------|--------|
| **Identificación** | `message_id`, `chat_id`, `from_phone`, `from_name` |
| **Mensaje** | `from_me`, `message_type`, `text_body`, `is_outbound` |
| **Tiempo** | `timestamp_unix`, `timestamp_lima_iso`, `date`, `hour` |
| **Contexto** | `weekday_es`, `month`, `source`, `device_id` |
| **Evento** | `channel_id`, `event_type`, `event_action`, `customer_id` |

</div>

---

## 📈 Sistema de Reportes

### 📊 Métricas Calculadas

<div align="center">

| Métrica | Descripción | Cálculo |
|---------|-------------|---------|
| 🗣️ **Total de Conversaciones** | Número único de chat_id | `COUNT(DISTINCT chat_id)` |
| 📈 **Tasa de Respuesta Propia** | Porcentaje de mensajes propios | `(from_me=true) / total * 100` |
| ⏰ **Horario Pico** | Hora con mayor volumen | `MODE(hour)` |
| 📱 **Origen Principal** | Fuente más frecuente | `MODE(source)` |
| 👤 **Cliente Más Activo** | Usuario con más mensajes | `MAX(from_name)` |

</div>

### 📊 Generación de Gráficos

<div align="center">

| Gráfico | Propósito | Herramienta |
|---------|-----------|-------------|
| 📈 **Línea** | Evolución de KPIs | QuickChart.io |
| 📊 **Barras** | Comparativo de métricas | QuickChart.io |
| 🥧 **Pastel** | Distribución de KPIs | QuickChart.io |
| 📅 **Diario** | Desempeño por día | QuickChart.io |

</div>

### 🎨 Formato de Reporte

```yaml
HTML:
  Estilos: CSS embebidos
  Responsive: Adaptable a pantallas
  Modal: Zoom interactivo para gráficos

Gráficos:
  Servicio: QuickChart.io
  Formato: PNG embebido
  Interactividad: Click para zoom
```

---

## 🔒 Consideraciones de Seguridad

### ⚠️ Problemas Identificados

<div align="center">

| Problema | Severidad | Impacto |
|----------|-----------|---------|
| 🚨 **Credenciales Expuestas** | 🔴 Crítico | API keys visibles en código |
| ⚠️ **URLs Temporales** | 🟡 Medio | Dependencia de servicios ngrok |
| 🔍 **Validación de Entrada** | 🟡 Medio | Falta validación en múltiples nodos |

</div>

### 🔒 Recomendaciones de Seguridad

<div align="center">

| Recomendación | Prioridad | Implementación |
|---------------|-----------|----------------|
| 🔐 **Variables de Entorno** | 🔴 Alta | Mover credenciales a configuración segura |
| ✅ **Validación de Entrada** | 🟡 Media | Implementar en todos los nodos |
| 📊 **Monitoreo** | 🟡 Media | Logs de seguridad y alertas |
| 🔄 **Rotación de Tokens** | 🟢 Baja | Rotación automática de tokens |

</div>

---

## 🎵 Servicio de Audio (agentTextVoice)

### 📁 **Estructura del Proyecto**

```
agentTextVoice/
├── app.py              # Servicio FastAPI principal
├── requirements.txt    # Dependencias Python
├── __pycache__/        # Cache de Python
└── [archivos locales]  # FFmpeg, Whisper (si aplica)
```

### 🔧 **Tecnologías del Servicio**

<div align="center">

| Componente | Versión | Propósito |
|------------|---------|-----------|
| **FastAPI** | Latest | Framework web asíncrono |
| **uvicorn** | Latest | Servidor ASGI |
| **speechrecognition** | Latest | Google Speech-to-Text |
| **gtts** | Latest | Google Text-to-Speech |
| **pydub** | Latest | Procesamiento de audio |
| **python-multipart** | Latest | Manejo de archivos |

</div>

### 🚀 **Configuración del Servicio**

```bash
# Instalación de dependencias
pip install -r requirements.txt

# Ejecución del servicio
python app.py
# Servidor corre en: http://localhost:8000
```

### 🌐 **Configuración con ngrok**

```bash
# Exponer el servicio a internet
ngrok http 8000

# URL temporal generada (ejemplo):
# https://abc123.ngrok-free.dev
```

### 📋 **Endpoints del Servicio**

#### 🎤 **Transcripción de Audio**
```http
POST /procesar_audio/
Content-Type: multipart/form-data

Input: audio_file (archivo de audio)
Output: {
  "status": "success",
  "texto_transcrito": "texto extraído",
  "mensaje": "Transcripción completada"
}
```

#### 🔊 **Síntesis de Voz**
```http
POST /texto_a_audio/
Content-Type: application/json

Input: {
  "texto": "texto a convertir",
  "idioma": "es"
}
Output: MP3 stream (archivo de audio)
```

### ⚙️ **Integración con n8n**

```yaml
Configuración en n8n:
  - HTTP Request nodes apuntan a URL de ngrok
  - Transcripción: [ngrok-url]/procesar_audio/
  - Síntesis: [ngrok-url]/texto_a_audio/
  - Headers: Content-Type apropiado
  - Body: FormData para audio, JSON para texto
```

---

## 🚀 Configuración de Despliegue

### 💻 Requisitos del Sistema

<div align="center">

| Componente | Requisito | Estado |
|------------|-----------|--------|
| 🟦 **n8n** | Versión compatible con typeVersion 4.7 | ✅ Requerido |
| 🟢 **Node.js** | Versión compatible con n8n | ✅ Requerido |
| 🐍 **Python 3.10** | Para servicio de audio FastAPI | ✅ Requerido |
| 🌐 **ngrok** | Para exponer servicio de audio | ✅ Requerido |
| 🧠 **Memoria** | Mínimo 2GB RAM | ✅ Requerido |
| 💾 **Almacenamiento** | 10GB para logs y datos | ✅ Requerido |

</div>

### 📋 Pasos de Instalación

<div align="center">

```bash
1️⃣ Instalar Python 3.10 y dependencias del servicio de audio
2️⃣ Configurar ngrok para exponer el servicio FastAPI
3️⃣ Configurar credenciales en n8n
4️⃣ Importar workflow JSON
5️⃣ Actualizar URLs de ngrok en el workflow
6️⃣ Configurar variables de entorno
7️⃣ Activar webhook
8️⃣ Probar flujos de trabajo
```

</div>

### 📊 Monitoreo

<div align="center">

| Área | Acción | Frecuencia |
|------|--------|------------|
| 📝 **Logs** | Revisar logs de n8n | Diario |
| 📈 **Métricas** | Monitorear uso de APIs | Semanal |
| 🚨 **Alertas** | Configurar alertas de fallos | Inmediato |
| 💾 **Backup** | Respaldar configuración | Semanal |

</div>

---

## Mapa de Conexiones del Workflow

### Conexiones Principales
```
WHATSAPP → If → Audio/text → [Captura Texto | Capturar Audio]
    ↓
Append or update row in sheet

Captura Texto → Code → IA INTENCIÓN CLIENTE → Switch1
    ↓
[Edit Fields → Code1 → SALUDO INICIAL → Saludo Whatsapp]
[AI CONVERSACIÓN → Edit Fields1 → If1 → Continuar Conversación]
```

### Flujo de Reportes
```
Schedule Trigger → ReportesSemanales → clean data → write message → write html → Send a message1
    ↓
Get row(s) in sheet → ReportesSemanales
```

---

## Clasificación de Intenciones

### Categorías Detectadas
1. **descargar-1.jpg** - Mouse gamer
2. **descargar-2.jpg** - Mesa gamer  
3. **COMPRAR** - Intención de compra
4. **PRECIO** - Consulta de precios
5. **SERVICIOS** - Preguntas sobre servicios
6. **CONVERSACION** - Saludos y conversación general
7. **NO DISPONIBLE** - Productos no disponibles

### Lógica de Clasificación
- **Palabras clave específicas** para cada categoría
- **Contexto del mensaje** considerado
- **Validación estricta** de coincidencias
- **Fallback** a CONVERSACION para casos ambiguos

---

## Configuración de Productos

### Mapeo de Imágenes
```javascript
// Lógica en Code1
if (producto.includes("silla") || producto.includes("silla gamer")) {
    urlImagen = "https://i.ibb.co/9mCgjcKr/silla.jpg";
} else if (producto.includes("mesa 1") || producto.includes("mesa gamer negra")) {
    urlImagen = "https://i.ibb.co/bcYNXfg/mesa1.jpg";
} else if (producto.includes("mesa 2") || producto.includes("mesa verde")) {
    urlImagen = "https://i.ibb.co/5gT2VMjV/mesa.jpg";
}
```

### URLs de Imágenes
- **Silla**: https://i.ibb.co/9mCgjcKr/silla.jpg
- **Mesa 1**: https://i.ibb.co/bcYNXfg/mesa1.jpg  
- **Mesa 2**: https://i.ibb.co/5gT2VMjV/mesa.jpg

---

## Sistema de Memoria Contextual

### Configuración de Memorias
- **Session Key**: Basado en chat_id único
- **Context Window**: 10 ventanas por memoria
- **Persistencia**: Mantiene contexto entre mensajes
- **Limpieza**: Automática después de 10 interacciones

### Tipos de Memoria
1. **Simple Memory2**: Saludos y presentaciones
2. **Simple Memory3**: Contexto de conversación
3. **Simple Memory4**: Datos para reportes
4. **Simple Memory5**: Clasificación de intenciones

---

<div align="center">

## 🎯 Resumen Ejecutivo

Este sistema representa una **solución empresarial completa** para automatización de ventas por WhatsApp, combinando tecnologías de vanguardia con una arquitectura robusta y escalable.

### 🏆 Fortalezas Principales
- ✅ **Automatización completa** del ciclo de ventas
- ✅ **Integración inteligente** de múltiples tecnologías  
- ✅ **Sistema de analytics** avanzado
- ✅ **Manejo contextual** de conversaciones
- ✅ **Procesamiento multimodal** (texto, audio, imágenes)
- ✅ **Servicio de audio propio** (FastAPI + ngrok)
- ✅ **STT/TTS integrado** con Google APIs

### ⚠️ Áreas de Atención
- 🔐 **Seguridad de credenciales** (crítico)
- ⚡ **Optimización de performance** (medio)
- 🛡️ **Manejo de errores** más robusto (medio)

---

**📋 Documentación Técnica Completa**  
*Sistema WhatsApp Ventas Orbit Store - Versión 3a778dc3-a446-4490-8303-95ec0bfb6703*

**👨‍💻 Autor:** Dan_Mayhuire

</div>
