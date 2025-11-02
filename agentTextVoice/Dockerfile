# Usa una imagen base de Python oficial
FROM python:3.10-slim

# Establece el directorio de trabajo
WORKDIR /app

# Copia el archivo de requisitos e instala las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# --- COPIA LOS ARCHIVOS CLAVE ---
# 1. Copia el ejecutable de Whisper (o donde lo tengas)
COPY whisper-cli.exe /app/
# 2. Copia el modelo ggml
COPY ggml-base.bin /app/
# 3. Copia el ejecutable de FFmpeg (o donde lo tengas)
COPY ffmpeg.exe /app/
# ---------------------------------

# Copia el código de la aplicación
COPY app.py .

# Comando para ejecutar la aplicación con Waitress
CMD ["python", "app.py"]
