import re
from youtube_transcript_api import YouTubeTranscriptApi
import validators


class YouTubeTranscriptExtractor:
    def __init__(self):
        self.api = YouTubeTranscriptApi()
    
    def extract_video_id(self, url):
        patterns = [
            r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
            r'(?:embed\/)([0-9A-Za-z_-]{11})',
            r'(?:watch\?v=)([0-9A-Za-z_-]{11})',
            r'(?:youtu\.be\/)([0-9A-Za-z_-]{11})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        if len(url) == 11 and re.match(r'^[0-9A-Za-z_-]{11}$', url):
            return url
        
        raise ValueError(f"Could not extract video ID from: {url}")
    
    def get_transcript(self, video_url, languages=['en']):
        if not validators.url(video_url) and len(video_url) != 11:
            raise ValueError("Invalid YouTube URL or video ID")
        
        video_id = self.extract_video_id(video_url)
        
        try:
            # Use the new API to fetch transcript
            transcript_data = self.api.fetch(video_id, languages=languages)
            
            formatted_transcript = self._format_transcript(transcript_data.snippets)
            
            return {
                'video_id': video_id,
                'language': transcript_data.language,
                'is_generated': transcript_data.is_generated,
                'text': formatted_transcript,
                'raw_data': transcript_data.snippets
            }
            
        except Exception as e:
            raise Exception(f"Failed to get transcript: {str(e)}")
    
    def _format_transcript(self, transcript_snippets):
        formatted_lines = []
        for snippet in transcript_snippets:
            text = snippet.text.strip()
            if text:
                formatted_lines.append(text)
        
        formatted_text = ' '.join(formatted_lines)
        formatted_text = re.sub(r'\s+', ' ', formatted_text)
        formatted_text = re.sub(r'\s+([.,!?;:])', r'\1', formatted_text)
        
        return formatted_text
