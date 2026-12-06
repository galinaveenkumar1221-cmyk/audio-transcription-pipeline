import argparse
import json
from pathlib import Path

from faster_whisper import WhisperModel


def transcribe_audio(audio_path: str) -> dict:
    """
    Transcribe an audio file using Faster-Whisper.
    Returns transcript, detected language, and timestamps.
    """

    file_path = Path(audio_path)

    # Validate input file
    if not file_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    if file_path.suffix.lower() not in [".wav", ".mp3"]:
        raise ValueError("Only WAV and MP3 files are supported.")

    if file_path.stat().st_size == 0:
        raise ValueError("The audio file is empty.")

    # Load the speech recognition model
    model = WhisperModel(
        "base",
        device="cpu",
        compute_type="int8"
    )

    # Generate transcription
    segments, info = model.transcribe(
        str(file_path),
        beam_size=5,
        vad_filter=True
    )

    transcript_segments = []
    full_text = []

    # Extract text and timestamps
    for segment in segments:
        text = segment.text.strip()

        if text:
            full_text.append(text)

            transcript_segments.append({
                "start": round(segment.start, 2),
                "end": round(segment.end, 2),
                "text": text
            })

    transcript = " ".join(full_text)

    if not transcript:
        raise ValueError("No speech could be detected in the audio.")

    return {
        "filename": file_path.name,
        "language": info.language,
        "language_probability": round(info.language_probability, 3),
        "duration_seconds": round(info.duration, 2),
        "transcription": transcript,
        "segments": transcript_segments
    }


def main():
    parser = argparse.ArgumentParser(
        description="Audio-to-text transcription pipeline"
    )

    parser.add_argument(
        "audio_file",
        help="Path to a WAV or MP3 audio file"
    )

    args = parser.parse_args()

    try:
        result = transcribe_audio(args.audio_file)

        print(json.dumps(result, indent=4, ensure_ascii=False))

        output_file = Path(args.audio_file).with_suffix(".json")

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)

        print(f"\nTranscription saved to: {output_file}")

    except Exception as error:
        print(f"Transcription failed: {error}")


if __name__ == "__main__":
    main()
