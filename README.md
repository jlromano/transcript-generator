# YouTube Transcript Generator

A Python tool that extracts transcripts from YouTube videos and converts them to well-formatted PDF documents.

## Features

- Extract transcripts from any YouTube video URL or video ID
- Support for multiple languages
- Automatic fallback to auto-generated captions if manual transcripts aren't available
- Clean, professional PDF formatting with metadata
- Batch processing capability
- Error handling and validation

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic usage:

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### With custom title:

```bash
python main.py "VIDEO_ID" --title "My Custom Title"
```

### Specify language preference:

```bash
python main.py "https://youtu.be/VIDEO_ID" --languages en,es,fr
```

### Custom output directory:

```bash
python main.py "VIDEO_ID" --output ./my-pdfs
```

## Command Line Arguments

- `url` (required): YouTube video URL or 11-character video ID
- `--title`: Custom title for the PDF document
- `--languages`: Comma-separated list of language codes to try (default: en-GB,en-US,pt-BR)
- `--output`: Output directory for PDF files (default: ./transcripts)

## Supported URL Formats

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- Direct video ID: `VIDEO_ID`

## Output

PDFs are saved in the specified output directory (default: `./transcripts/`) with the filename format: `VIDEO_ID_YYYYMMDD_HHMMSS.pdf`

Each PDF includes:
- Video title (if provided)
- Video URL and ID
- Language information
- Generation timestamp
- Formatted transcript text

## Error Handling

The tool handles common errors including:
- Invalid YouTube URLs
- Videos without available transcripts
- Network connectivity issues
- Missing video IDs

## Dependencies

- `youtube-transcript-api`: For extracting YouTube transcripts
- `reportlab`: For PDF generation
- `validators`: For URL validation
- `python-dotenv`: For environment configuration

## License

This project is provided as-is for educational purposes.