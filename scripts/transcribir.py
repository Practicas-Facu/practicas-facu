# -*- coding: utf-8 -*-
r"""
Transcribe a texto las clases en video de una carpeta, con faster-whisper.

Deja al lado de cada video un .txt con el mismo nombre y marcas de tiempo.
Si lo cortás (Ctrl+C) o se apaga la PC, lo volvés a correr y sigue desde donde
quedó: saltea los videos que ya tienen su .txt.

Uso:
    py -3.12 transcribir.py                      -> usa la CARPETA de abajo
    py -3.12 transcribir.py "D:\otra\carpeta"    -> usa la carpeta que le pases
"""
import os
import sys
import time
from pathlib import Path

# ------------------------------ AJUSTES ------------------------------
CARPETA = r"C:\Users\matia\Mi unidad\Facu\Materias\28.Inmunologia"

# Calidad contra velocidad:
#   "large-v3-turbo"  la mejor relación; reconoce bien los términos técnicos
#   "medium"          intermedio
#   "small"           bastante más rápido, con más errores en vocabulario técnico
MODELO = "large-v3-turbo"

IDIOMA = "es"
EXTENSIONES = {".mp4", ".mkv", ".mov", ".avi", ".webm", ".m4a", ".mp3", ".wav", ".aac", ".ogg", ".opus", ".flac"}
# ---------------------------------------------------------------------


def hms(seg):
    seg = int(seg)
    h, resto = divmod(seg, 3600)
    m, s = divmod(resto, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main():
    carpeta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(CARPETA)
    if not carpeta.is_dir():
        sys.exit(f"No encuentro la carpeta: {carpeta}")

    videos = sorted(p for p in carpeta.rglob("*") if p.suffix.lower() in EXTENSIONES)
    pendientes = [v for v in videos if not v.with_suffix(".txt").exists()]
    print(f"{len(videos)} videos en la carpeta, {len(pendientes)} sin transcribir.")
    if not pendientes:
        return

    from faster_whisper import WhisperModel, BatchedInferencePipeline

    print(f"Cargando el modelo {MODELO}. La primera vez lo descarga (1-2 GB), puede tardar.")
    modelo = WhisperModel(MODELO, device="cpu", compute_type="int8",
                          cpu_threads=os.cpu_count() or 4)
    pipe = BatchedInferencePipeline(model=modelo)

    for n, video in enumerate(pendientes, 1):
        print(f"\n[{n}/{len(pendientes)}] {video.name}")
        t0 = time.time()
        segmentos, info = pipe.transcribe(str(video), language=IDIOMA,
                                          batch_size=8, vad_filter=True)
        lineas = []
        for s in segmentos:
            lineas.append(f"[{hms(s.start)}] {s.text.strip()}")
            print(f"\r  {hms(s.end)} de {hms(info.duration)}", end="", flush=True)

        # Se escribe a un archivo temporal y recién al final se renombra:
        # así un corte a la mitad nunca deja un .txt incompleto.
        destino = video.with_suffix(".txt")
        temporal = video.with_name(video.stem + ".txt.parcial")
        temporal.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        temporal.replace(destino)

        dur = time.time() - t0
        print(f"\n  Listo en {hms(dur)} ({info.duration / dur:.1f}x tiempo real) -> {destino.name}")

    print("\nTerminado.")


if __name__ == "__main__":
    main()
