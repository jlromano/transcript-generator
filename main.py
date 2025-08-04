#!/usr/bin/env python3

import sys
import argparse
from youtube_extractor import YouTubeTranscriptExtractor
from pdf_generator import PDFGenerator
import os


def main():
    parser = argparse.ArgumentParser(
        description='Generate PDF transcripts from YouTube videos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
  python main.py VIDEO_ID
  python main.py "https://youtu.be/VIDEO_ID" --title "My Video Title"
  python main.py VIDEO_ID --languages en,es,fr --output ./my-transcripts
        '''
    )
    
    parser.add_argument(
        'url',
        help='YouTube video URL or video ID'
    )
    
    parser.add_argument(
        '--title',
        help='Custom title for the PDF document',
        default=None
    )
    
    parser.add_argument(
        '--languages',
        help='Comma-separated list of language codes to try (default: en-GB,en-US,pt-BR)',
        default='en-GB,en-US,pt-BR'
    )
    
    parser.add_argument(
        '--output',
        help='Output directory for PDF files (default: ./transcripts)',
        default='transcripts'
    )
    
    args = parser.parse_args()
    
    languages = [lang.strip() for lang in args.languages.split(',')]
    
    print(f"🎥 Processing YouTube video: {args.url}")
    print(f"📝 Language preference: {', '.join(languages)}")
    
    try:
        extractor = YouTubeTranscriptExtractor()
        print("⏳ Extracting transcript...")
        transcript_data = extractor.get_transcript(args.url, languages=languages)
        
        print(f"✅ Transcript extracted successfully!")
        print(f"   Language: {transcript_data['language']}")
        print(f"   Auto-generated: {'Yes' if transcript_data['is_generated'] else 'No'}")
        print(f"   Length: {len(transcript_data['text'])} characters")
        
        generator = PDFGenerator(output_dir=args.output)
        print("📄 Generating PDF...")
        pdf_path = generator.generate_pdf(
            transcript_data,
            args.url,
            title=args.title
        )
        
        absolute_path = os.path.abspath(pdf_path)
        print(f"✨ PDF generated successfully!")
        print(f"📁 Saved to: {absolute_path}")
        
        return 0
        
    except ValueError as e:
        print(f"❌ Invalid input: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
