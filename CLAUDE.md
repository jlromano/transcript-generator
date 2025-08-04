# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

YouTube Transcript Generator - A Python tool that extracts transcripts from YouTube videos and converts them to well-formatted PDF documents.

## Development Commands

### Setup
```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Basic usage with YouTube URL
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Using video ID directly
python main.py "VIDEO_ID"

# With custom title
python main.py "VIDEO_ID" --title "Custom Title"

# Multiple language fallback
python main.py "VIDEO_ID" --languages en,es,fr

# Custom output directory
python main.py "VIDEO_ID" --output ./custom-directory
```

## Architecture

### Core Modules

**YouTubeTranscriptExtractor** (`youtube_extractor.py`)
- Extracts video ID from various YouTube URL formats
- Fetches transcripts using youtube-transcript-api
- Handles language preferences with fallback to auto-generated captions
- Returns structured transcript data with metadata

**PDFGenerator** (`pdf_generator.py`)
- Creates formatted PDFs using ReportLab
- Implements custom styling for professional appearance
- Splits transcript text into readable paragraphs
- Handles special character encoding for PDF compatibility
- Saves files with timestamp-based naming convention

**Main Entry Point** (`main.py`)
- Command-line interface using argparse
- Orchestrates extraction and PDF generation
- Provides user feedback with emoji status indicators
- Error handling with appropriate exit codes

### Data Flow
1. User provides YouTube URL/ID via CLI
2. `YouTubeTranscriptExtractor` validates input and fetches transcript
3. Transcript data (text, language, metadata) passed to `PDFGenerator`
4. PDF created in output directory with timestamped filename
5. Success/failure status returned to user

### Output Structure
- Default output directory: `./transcripts/`
- Filename format: `{VIDEO_ID}_{YYYYMMDD_HHMMSS}.pdf`
- PDF includes metadata (URL, language, generation time) and formatted transcript text