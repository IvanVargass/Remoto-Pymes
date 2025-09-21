from pydub import AudioSegment
from pydub.utils import make_chunks
import os

# Crear la carpeta si no existe
output_folder = "fragmentos_audio_50_segundos"
os.makedirs(output_folder, exist_ok=True)

# Cargar el audio
audio = AudioSegment.from_file("./dataset-audios/mas de 30 minutos/Luisito-Entrevista.mp3")
# chunk_length = 5 * 60 * 1000  # 5 minutos en milisegundos
chunk_length = 50 * 1000  # 50 segundos en milisegundos (50 * 1000)

# Crear los fragmentos
chunks = make_chunks(audio, chunk_length)

max_fragmentos=5
# Limitar a los primeros X fragmentos
chunks = chunks[:max_fragmentos]

# Exportar cada fragmento a la carpeta
for i, chunk in enumerate(chunks):
    chunk_name = f"fragmento_{i:03d}.mp3"
    output_path = os.path.join(output_folder, chunk_name)
    chunk.export(output_path, format="mp3")
    print(f"Exportado: {output_path}")

print("¡Proceso completado!")