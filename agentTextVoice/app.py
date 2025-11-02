from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from pydub import AudioSegment
import speech_recognition as sr
from gtts import gTTS
import io
import os
import uvicorn
import uuid
from pydantic import BaseModel 
import base64
import re


# Define la estructura de datos para la petición de texto
class TextRequest(BaseModel):
    texto: str
    idioma: str = "es" 

# Inicializar la aplicación y el motor de reconocimiento de voz
app = FastAPI()
r = sr.Recognizer()

# ==============================================================================
# 1. FUNCIÓN: VOZ A TEXTO (STT) - Devuelve SOLO JSON con el texto.
# URL: /procesar_audio/
# ==============================================================================

@app.post("/procesar_audio/")
async def procesar_audio(audio_file: UploadFile = File(...)):
    """
    Recibe audio, lo transcodifica (FFmpeg), lo transcribe (Google STT) 
    y devuelve solo el texto transcrito en formato JSON.
    """
    
    file_id = str(uuid.uuid4())
    temp_input_path = f"input_{file_id}.{audio_file.filename.split('.')[-1]}"
    temp_wav_path = f"output_{file_id}.wav"
    texto_transcrito = ""
    
    try:
        # 1. Transcodificación del archivo recibido (.ogg, .m4a) a WAV (FFmpeg/pydub)
        content = await audio_file.read()
        with open(temp_input_path, "wb") as f:
            f.write(content)

        audio = AudioSegment.from_file(temp_input_path)
        audio.export(temp_wav_path, format="wav")

        # 2. Transcribir el archivo WAV usando Google STT
        with sr.AudioFile(temp_wav_path) as source:
            audio_data = r.record(source)
            texto_transcrito = r.recognize_google(audio_data, language="es-ES")
        
        
        # 3. Devolver la respuesta JSON con el texto (SIN GENERAR NI DEVOLVER AUDIO)
        return JSONResponse(content={
            "status": "success",
            "texto_transcrito": texto_transcrito.strip(), # El texto que n8n usará
            "mensaje": "Transcripción completada y lista para la lógica de n8n."
        })

    except sr.UnknownValueError:
        # Manejo de error si no se entiende el audio
        raise HTTPException(status_code=400, detail="Error: Audio no pudo ser entendido. Demasiado ruido o no hay voz.")
    except Exception as e:
        error_msg = f"Error crítico al procesar el audio. Asegúrese de que FFmpeg esté accesible en su sistema. Error: {e}"
        raise HTTPException(status_code=500, detail=error_msg)
        
    finally:
        # 4. Limpieza
        if os.path.exists(temp_input_path): os.remove(temp_input_path)
        if os.path.exists(temp_wav_path): os.remove(temp_wav_path)

# ==============================================================================
# 2. FUNCIÓN: TEXTO A AUDIO (TTS) - Totalmente independiente.
# URL: /texto_a_audio/
# ==============================================================================

def limpiar_texto(texto: str) -> str:
    """
    Elimina emojis, caracteres especiales y símbolos que la TTS leería mal.
    """
    # Regex robusta para español: conserva letras, números, espacios, acentos, ñ/Ñ y puntuación básica.
    # [^\w\sáéíóúÁÉÍÓÚüÜñÑ.,:;?!-] busca cualquier cosa EXCEPTO lo que está dentro.
    # El flag re.UNICODE es crucial para manejar correctamente caracteres especiales.
    # Lo que no coincide es reemplazado por un espacio simple o cadena vacía.
    
    # 1. Eliminar Emojis y caracteres especiales:
    # Usamos una expresión más simple y general para eliminar la mayoría de símbolos
    # que no son texto, números o puntuación común.
    clean_text = re.sub(r'[^\w\sáéíóúÁÉÍÓÚüÜñÑ.,:;?!-]', '', texto, flags=re.UNICODE)

    # 2. Reemplazar múltiples espacios con uno solo y limpiar los extremos.
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()

    return clean_text

@app.post("/texto_a_audio/")
async def texto_a_audio(request_data: TextRequest):
    """
    Recibe texto en formato JSON y devuelve un archivo de audio MP3 (Streaming).
    """
    try:
        # 1. LIMPIEZA DEL TEXTO: Aplicamos la función de limpieza aquí
        texto_limpio = limpiar_texto(request_data.texto)
        
        if not texto_limpio.strip():
            # Manejar el caso donde el texto queda vacío después de la limpieza
            raise HTTPException(status_code=400, detail="El texto resultante después de la limpieza está vacío.")

        # 2. GENERACIÓN DEL AUDIO: Usamos el texto limpio
        tts = gTTS(text=texto_limpio, lang=request_data.idioma, slow=False)
        mp3_fp = io.BytesIO()
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0) 
        
        # 3. Devolver el archivo MP3 a n8n (StreamingResponse)
        return StreamingResponse(
            mp3_fp,
            media_type="audio/mp3",
            headers={
                "Content-Disposition": "attachment; filename=tts_output.mp3"
            }
        )
        
    except Exception as e:
        error_msg = f"Error al generar TTS: {e}"
        # Es mejor usar 500 para errores internos del servidor.
        raise HTTPException(status_code=500, detail=error_msg)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
