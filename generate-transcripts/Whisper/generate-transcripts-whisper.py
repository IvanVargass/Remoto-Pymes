import os
import whisper
import json
from typing import Dict, Any

class WhisperTranscriber:
    def __init__(self, model_size: str = "medium", language: str = "es"):
        self.model_size = model_size
        self.language = language
        self.model = None
        self.load_model()
    
    def load_model(self):
        self.model = whisper.load_model(self.model_size)
    
    def transcribe_audio(self, audio_file: str, output_dir: str, metadata_file: str = None, optimize_params: bool = True):
        # Se valida si existe el audio
        if not os.path.exists(audio_file):
            raise FileNotFoundError(f"Archivo no encontrado: {audio_file}")
        
        # Convertir audio a formato optimizado si es necesario
        working_audio = audio_file
        temp_audio_created = False
        
        # Si no es WAV, convertir a formato optimizado
        if not audio_file.lower().endswith('.wav'):
            temp_audio = os.path.splitext(audio_file)[0] + "_optimized.wav"
            if self.optimize_audio_format(audio_file, temp_audio):
                working_audio = temp_audio
                temp_audio_created = True
        
        try:
            # Configuración de transcripción
            transcribe_params = {
                'language': self.language,
                'verbose': False,
                'task': 'transcribe'
            }
            
            # Parámetros optimizados para mejor precisión
            if optimize_params:
                transcribe_params.update({
                    'temperature': 0.0,      # Sin aleatoriedad
                    'beam_size': 5,          # Búsqueda más exhaustiva
                    'best_of': 5,            # Múltiples muestras
                    'patience': 1.0,
                    'condition_on_previous_text': False
                })
            
            # Ejecutamos modelo y generamos transcripción
            result = self.model.transcribe(working_audio, **transcribe_params)
            full_text = result["text"].strip()

            # Crear directorio de salida si no existe
            os.makedirs(output_dir, exist_ok=True)

            base_name = os.path.splitext(os.path.basename(audio_file))[0]
            output_path = os.path.join(output_dir, f"{base_name}.json")

            # Cargar metadatos existentes si se proporciona archivo
            metadata = self._load_metadata(metadata_file) if metadata_file else {}
            
            # Agregar transcripción a los metadatos
            metadata["transcription"] = full_text
            
            # Guardar JSON combinado
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)

            # Limpiar archivo temporal si se creó
            if temp_audio_created and os.path.exists(working_audio):
                os.remove(working_audio)
            
            return full_text, output_path
            
        except Exception as e:
            # Limpiar archivo temporal si se creó
            if temp_audio_created and os.path.exists(working_audio):
                os.remove(working_audio)

            print(f"Error en transcripción: {e}")

            return None, None
    
    def _load_metadata(self, metadata_file: str) -> Dict[str, Any]:
        try:
            with open(metadata_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error cargando metadatos: {e}")
            return {}
    
    def optimize_audio_format(self, input_path: str, output_path: str) -> bool:
        try:
            import subprocess
            
            cmd = [
                'ffmpeg', '-i', input_path,
                '-ar', '16000',     # 16kHz sample rate
                '-ac', '1',         # Mono
                '-acodec', 'pcm_s16le',  # PCM 16-bit
                '-y',               # Sobrescribir si existe
                output_path
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            return True
            
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("FFmpeg no disponible, usando archivo original")
            return False
        
def main():
    MODEL_SIZE = "medium"
    LANGUAGE = "es"
    audio_file = "./fragmentos_audios_5_minutos/fragmento_000.mp3"
    output_directory = "./transcripciones_optimizadas"
    metadata_file = "./dataset-audios/metadatos-llamadas/Luisito-Entrevista.json" 

    transcriber = WhisperTranscriber(model_size=MODEL_SIZE, language=LANGUAGE)
    
    full_text, output_path = transcriber.transcribe_audio(
        audio_file=audio_file,
        output_dir=output_directory,
        metadata_file=metadata_file,
        optimize_params=True
    )

    if full_text:
        print(f"Transcripción completada. Archivo guardado en: {output_path}")
    
if __name__ == "__main__":
    main()