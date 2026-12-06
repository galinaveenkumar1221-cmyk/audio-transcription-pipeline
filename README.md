# Audio Transcription Pipeline

## Project Overview

This project is a Python-based audio transcription pipeline that converts audio files into text using the Faster-Whisper speech recognition model.

It supports WAV and MP3 audio files and generates timestamped transcription segments along with the detected language and audio duration.

## Key Features

- Audio-to-text transcription using Faster-Whisper.
- Supports WAV and MP3 audio formats.
- Detects the spoken language automatically.
- Generates timestamps for each transcription segment.
- Uses Voice Activity Detection (VAD) to filter non-speech sections.
- Exports transcription results in structured JSON format.
- Includes input validation and error handling.

## Technology Stack

- Python
- Faster-Whisper
- JSON

## Project Structure

```text
audio-transcription-pipeline/
│
├── transcribe.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/galinaveenkumar1221-cmyk/audio-transcription-pipeline.git
cd audio-transcription-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the transcription script by providing an audio file path.

```bash
python transcribe.py sample.wav
```

For MP3:

```bash
python transcribe.py sample.mp3
```

The script processes the audio and prints the transcription result in JSON format.

It also saves the output to a JSON file with the same base filename as the input audio.

## Sample Output

```json
{
    "filename": "sample.wav",
    "language": "en",
    "language_probability": 0.98,
    "duration_seconds": 12.5,
    "transcription": "Hello, welcome to the audio transcription pipeline.",
    "segments": [
        {
            "start": 0.0,
            "end": 3.5,
            "text": "Hello, welcome to the audio transcription pipeline."
        }
    ]
}
```

The values above are illustrative sample output.

## Design Decisions

- **Faster-Whisper:** Selected as an efficient implementation of Whisper for speech recognition.
- **Base model:** Provides a practical balance between transcription quality and computational requirements.
- **CPU execution:** Uses INT8 quantization to reduce memory consumption and support CPU-based execution.
- **Timestamped segments:** Preserves start and end times for each recognized speech segment.
- **JSON output:** Provides a structured format suitable for downstream applications and integrations.
- **Validation:** Checks file existence, supported extensions, and empty files before processing.

## Assumptions and Limitations

- The current implementation supports WAV and MP3 files.
- Python and the required dependencies must be installed.
- The first model execution may download the Faster-Whisper model.
- CPU performance depends on the available system resources.
- The current implementation processes one audio file at a time.

## Future Improvements

- Expose transcription through a FastAPI REST API.
- Support additional audio formats.
- Implement asynchronous processing for large audio files.
- Add background job processing for concurrent requests.
- Add logging, monitoring, and retry mechanisms.

## Author

AI Engineer | Python | Machine Learning | Generative AI
