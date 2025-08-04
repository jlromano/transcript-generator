from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors
from datetime import datetime
import os
import re


class PDFGenerator:
    def __init__(self, output_dir="transcripts"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=11,
            textColor=colors.HexColor('#333333'),
            alignment=TA_JUSTIFY,
            spaceAfter=12,
            leading=16,
            firstLineIndent=0
        ))
        
        self.styles.add(ParagraphStyle(
            name='Metadata',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#666666'),
            spaceAfter=6,
            alignment=TA_CENTER
        ))
    
    def generate_pdf(self, transcript_data, video_url, title=None):
        video_id = transcript_data['video_id']
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{video_id}_{timestamp}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        doc = SimpleDocTemplate(
            filepath,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=72
        )
        
        story = []
        
        if title:
            clean_title = self._clean_text_for_pdf(title)
            story.append(Paragraph(clean_title, self.styles['CustomTitle']))
        else:
            story.append(Paragraph("YouTube Video Transcript", self.styles['CustomTitle']))
        
        story.append(Spacer(1, 0.2 * inch))
        
        metadata = []
        metadata.append(f"Video URL: {video_url}")
        metadata.append(f"Video ID: {video_id}")
        metadata.append(f"Language: {transcript_data['language']}")
        metadata.append(f"Auto-generated: {'Yes' if transcript_data['is_generated'] else 'No'}")
        metadata.append(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        
        for meta in metadata:
            story.append(Paragraph(meta, self.styles['Metadata']))
        
        story.append(Spacer(1, 0.3 * inch))
        story.append(Paragraph("<b>Transcript:</b>", self.styles['Heading2']))
        story.append(Spacer(1, 0.2 * inch))
        
        text = transcript_data['text']
        paragraphs = self._split_into_paragraphs(text)
        
        for para in paragraphs:
            clean_para = self._clean_text_for_pdf(para)
            if clean_para:
                story.append(Paragraph(clean_para, self.styles['CustomBody']))
        
        doc.build(story)
        
        return filepath
    
    def _split_into_paragraphs(self, text, sentences_per_para=5):
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        paragraphs = []
        current_para = []
        
        for i, sentence in enumerate(sentences):
            current_para.append(sentence)
            if (i + 1) % sentences_per_para == 0 or i == len(sentences) - 1:
                paragraphs.append(' '.join(current_para))
                current_para = []
        
        return paragraphs
    
    def _clean_text_for_pdf(self, text):
        text = text.replace('&', '&amp;')
        text = text.replace('<', '&lt;')
        text = text.replace('>', '&gt;')
        text = text.replace('"', '&quot;')
        text = text.replace("'", '&apos;')
        
        text = ''.join(char if ord(char) < 128 or char in 'àáäâèéëêìíïîòóöôùúüûñç' 
                      else ' ' for char in text)
        
        return text.strip()