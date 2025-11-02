from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydub import AudioSegment
import speech_recognition as sr
import uuid
import os
import uvicorn

app = FastAPI()
r = sr.Recognizer()

@app.post("/procesar_audio/")
async def procesar_audio(audio_file: UploadFile = File(...)):
    """
    Recibe un archivo MP3, lo convierte a WAV y lo transcribe con Google SpeechRecognition.
    Devuelve texto en JSON.
    """
    file_id = str(uuid.uuid4())
    temp_mp3 = f"temp_{file_id}.mp3"
    temp_wav = f"temp_{file_id}.wav"

    try:
        # Guardar el archivo temporalmente
        content = await audio_file.read()
        if not content:
            raise HTTPException(status_code=400, detail="Archivo vacío o no cargado correctamente.")
        
        with open(temp_mp3, "wb") as f:
            f.write(content)

        # Convertir MP3 → WAV (requiere FFmpeg instalado)
        # Convertir MP3 → WAV (requiere FFmpeg instalado)
        audio = AudioSegment.from_mp3(temp_mp3)
        audio = audio.set_channels(1)
        audio = audio.set_frame_rate(16000)
        #    🔥 Fuerza formato PCM lineal compatible con Google
        audio.export(temp_wav, format="wav", parameters=["-acodec", "pcm_s16le"])

        # Transcribir con Google STT
        with sr.AudioFile(temp_wav) as source:
            audio_data = r.record(source)
            texto = r.recognize_google(audio_data, language="es-ES")

        return JSONResponse(content={
            "status": "success",
            "texto": texto.strip()
        })

    except sr.UnknownValueError:
        raise HTTPException(status_code=400, detail="No se entendió el audio. Intenta con una grabación más clara.")
    except sr.RequestError as e:
        raise HTTPException(status_code=502, detail=f"Error al conectar con Google STT: {e}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar el MP3. Verifica que FFmpeg esté instalado. Detalle: {e}")
    finally:
        # Limpiar archivos temporales
        for f in [temp_mp3, temp_wav]:
            if os.path.exists(f):
                os.remove(f)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
