import ffmpeg

def extract_audio(video_path: str, output_path: str):
    (
        ffmpeg
        .input(video_path)
        .output(output_path, format='wav', acodec='pcm_s16le', ac=1, ar='16k')
        .run(overwrite_output=True)
    )
    return output_path