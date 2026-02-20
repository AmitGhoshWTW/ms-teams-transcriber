# import os
# from app.services.audio_extractor import extract_audio
# from app.services.whisper_transcriber import transcribe_audio
# from app.services.ollama_formatter import format_transcript
# from app.config import RECORDINGS_DIR, TRANSCRIPTS_DIR

# os.makedirs(TRANSCRIPTS_DIR, exist_ok=True)

# def process_meeting(video_filename: str):

#     video_path = os.path.join(RECORDINGS_DIR, video_filename)
#     audio_path = video_path.replace(".mp4", ".wav")

#     print("Extracting audio...")
#     extract_audio(video_path, audio_path)

#     print("Transcribing audio...")
#     raw_text = transcribe_audio(audio_path)

#     print("Formatting transcript with Ollama...")
#     formatted_text = format_transcript(raw_text)

#     output_path = os.path.join(
#         TRANSCRIPTS_DIR,
#         video_filename.replace(".mp4", ".txt")
#     )

#     with open(output_path, "w", encoding="utf-8") as f:
#         f.write(formatted_text)

#     return output_path

import os
from app.services.audio_extractor import extract_audio
from app.services.whisper_transcriber import transcribe_audio
from app.services.ollama_formatter import format_transcript
from app.services.summarizer import generate_summary
from app.services.mom_generator import generate_mom
from app.config import RECORDINGS_DIR, TRANSCRIPTS_DIR


os.makedirs(TRANSCRIPTS_DIR, exist_ok=True)


def process_meeting(video_filename: str):

    video_path = os.path.join(RECORDINGS_DIR, video_filename)
    audio_path = video_path.replace(".mp4", ".wav")

    print("Extracting audio...")
    extract_audio(video_path, audio_path)

    print("Transcribing audio...")
    raw_text = transcribe_audio(audio_path)

    print("Formatting transcript...")
    formatted_text = format_transcript(raw_text)

    print("Generating summary...")
    summary = generate_summary(formatted_text)

    print("Generating MOM...")
    mom = generate_mom(formatted_text)

    base_name = video_filename.replace(".mp4", "")

    transcript_file = os.path.join(TRANSCRIPTS_DIR, f"{base_name}_transcript.txt")
    summary_file = os.path.join(TRANSCRIPTS_DIR, f"{base_name}_summary.txt")
    mom_file = os.path.join(TRANSCRIPTS_DIR, f"{base_name}_mom.txt")

    with open(transcript_file, "w", encoding="utf-8") as f:
        f.write(formatted_text)

    with open(summary_file, "w", encoding="utf-8") as f:
        f.write(summary)

    with open(mom_file, "w", encoding="utf-8") as f:
        f.write(mom)

    return {
        "transcript": transcript_file,
        "summary": summary_file,
        "mom": mom_file
    }