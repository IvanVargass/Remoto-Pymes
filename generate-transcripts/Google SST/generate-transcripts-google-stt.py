import time
import os
import wave
import contextlib
import subprocess
from typing import Optional
from google.cloud import speech
from google.api_core.exceptions import GoogleAPIError

# Datasets de audios -> https://commonvoice.mozilla.org/es/datasets

JSON_PATH = "./api-key/speech-analytics-472515-656a59f4dcf7.json"
LANG = "es-CO"
DEFAULT_TIMEOUT = 600

client = speech.SpeechClient.from_service_account_file(JSON_PATH)

def get_wav_info(path: str):
    with contextlib.closing(wave.open(path, "rb")) as wf:
        channels = wf.getnchannels()
        sample_rate = wf.getframerate()
        frames = wf.getnframes()
        duration = frames / float(sample_rate)
    return sample_rate, channels, duration

def convert_to_wav_mono_16khz(src_path: str, dst_path: str):
    cmd = ["ffmpeg", "-y", "-i", src_path, "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", dst_path]
    subprocess.run(cmd, check=True)

def transcribe_file(audio_file: str, save_txt: bool = True, timeout: int = DEFAULT_TIMEOUT) -> Optional[str]:

    start_time = time.time()  # Marca de tiempo inicial

    if not os.path.exists(audio_file):
        raise FileNotFoundError(f"No existe: {audio_file}")

    # Si no es WAV, opcionalmente convertir
    if not audio_file.lower().endswith(".wav"):
        tmp_wav = os.path.splitext(audio_file)[0] + "_conv.wav"
        print("Convirtiendo a WAV 16kHz mono:", tmp_wav)
        convert_to_wav_mono_16khz(audio_file, tmp_wav)
        working_path = tmp_wav
    else:
        working_path = audio_file

    # Obtener info (sample rate, canales, duración) — útil para decidir recognize vs long_running
    sample_rate, channels, duration = get_wav_info(working_path)
    print(f"Info: sample_rate={sample_rate}, channels={channels}, duration={duration:.2f}s")

    # Leer binario del audio
    with open(working_path, "rb") as f:
        audio_content = f.read()
        
    audio = speech.RecognitionAudio(content=audio_content)

    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        sample_rate_hertz=sample_rate,
        language_code=LANG,
        # enable_automatic_punctuation=True,
        # enable_word_time_offsets=True,
        max_alternatives=1,
        model="default"
    )

    # Elegir método según duración
    try:
        operation = client.long_running_recognize(config=config, audio=audio)
        response = operation.result(timeout=timeout)
    except GoogleAPIError as e:
        print("Google API error:", e)
        return None
    except Exception as e:
        print("Error general:", e)
        return None

    segments = []
    for result in response.results:
        alt = result.alternatives[0]
        segments.append({
            "text": alt.transcript,
            "confidence": alt.confidence
        })

    full_text = " ".join([seg["text"] for seg in segments]).strip()

    end_time = time.time()  # Marca de tiempo final
    execution_time = end_time - start_time

    if save_txt:
        # Crear carpeta transcripciones si no existe
        transcripciones_folder = "transcripciones"
        os.makedirs(transcripciones_folder, exist_ok=True)
    
        # Obtener el nombre del archivo sin extensión
        base_name = os.path.splitext(os.path.basename(audio_file))[0]
    
        # Crear la ruta completa del archivo de texto
        out_path = os.path.join(transcripciones_folder, base_name + ".txt")
    
        with open(out_path, "w", encoding="utf-8") as of:
            of.write(full_text)
        print("Transcripción guardada en:", out_path)

    return full_text, execution_time

if __name__ == "__main__":
    texto, execution_time = transcribe_file("./fragmentos_audios_50_segundos/fragmento_000.mp3")
    print("Transcripción:\n", texto)
    print(f"Tiempo en segundos: {execution_time:.2f}") # 8.97 segundos -> Mismo audio de 50 segundos
