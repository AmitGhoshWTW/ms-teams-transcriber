# import whisper
# from app.config import WHISPER_MODEL

# model = whisper.load_model(WHISPER_MODEL)

# def transcribe_audio(audio_path: str):
#     result = model.transcribe(audio_path)
#     return result["text"]

# With Faster whisper

from faster_whisper import WhisperModel

model = WhisperModel(
    "base",
    device="cpu",  # change to "cuda" if GPU
    compute_type="int8"
)

# model = WhisperModel("base", device="cuda", compute_type="float16")

def transcribe_audio(audio_path: str):

    segments, _ = model.transcribe(audio_path)

    full_text = ""
    for segment in segments:
        full_text += segment.text + " "

    return full_text