"""Table-aware PDF parsing for clinical dental documents."""

import re
from typing import List, Dict, Any
import pdfplumber
from dataclasses import dataclass


@dataclass
class ParsedChunk:
    """Represents a parsed chunk with metadata."""
    content: str
    metadata: Dict[str, Any]


class TableAwarePDFParser:
    """Parse PDFs with special handling for clinical tables."""
    
    def __init__(self, preserve_tables: bool = True):
        self.preserve_tables = preserve_tables
    
    def parse_pdf(self, pdf_path: str) -> List[ParsedChunk]:
        """
        Parse PDF with table-aware extraction.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            List of ParsedChunk objects with content and metadata
        """
        chunks = []
        
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, start=1):
                # Extract tables first
                tables = page.extract_tables() if self.preserve_tables else []
                
                # Extract text
                text = page.extract_text() or ""
                
                # Process tables into markdown
                table_texts = []
                if tables:
                    for table_idx, table in enumerate(tables):
                        if table and len(table) > 0:
                            markdown_table = self._table_to_markdown(table)
                            table_texts.append(markdown_table)
                            
                            # Create a dedicated chunk for each table
                            section_title = self._extract_section_from_page(text, table_idx)
                            
                            chunks.append(ParsedChunk(
                                content=markdown_table,
                                metadata={
                                    "source_file": pdf_path,
                                    "page_number": page_num,
                                    "section_title": section_title,
                                    "content_type": "table",
                                    "topic_tag": self._extract_topic_tag(section_title, markdown_table)
                                }
                            ))
                
                # Remove table content from text (approximate)
                for table_text in table_texts:
                    # Remove table headers/content that might appear in extracted text
                    if table_text:
                        first_line = table_text.split('\n')[0][:50]
                        text = text.replace(first_line, '')
                
                # Split remaining text by sections
                sections = self._split_by_sections(text)
                
                for section_title, section_text in sections:
                    if section_text.strip():
                        chunks.append(ParsedChunk(
                            content=section_text.strip(),
                            metadata={
                                "source_file": pdf_path,
                                "page_number": page_num,
                                "section_title": section_title,
                                "content_type": "prose",
                                "topic_tag": self._extract_topic_tag(section_title, section_text)
                            }
                        ))
        
        return chunks
    
    def _table_to_markdown(self, table: List[List[str]]) -> str:
        """Convert table array to markdown format."""
        if not table or len(table) == 0:
            return ""
        
        # Clean cells
        cleaned_table = []
        for row in table:
            cleaned_row = [str(cell).strip() if cell else "" for cell in row]
            cleaned_table.append(cleaned_row)
        
        # Build markdown
        markdown_lines = []
        
        # Header row
        if len(cleaned_table) > 0:
            header = cleaned_table[0]
            markdown_lines.append("| " + " | ".join(header) + " |")
            markdown_lines.append("| " + " | ".join(["---"] * len(header)) + " |")
        
        # Data rows
        for row in cleaned_table[1:]:
            # Pad row if needed
            while len(row) < len(cleaned_table[0]):
                row.append("")
            markdown_lines.append("| " + " | ".join(row[:len(cleaned_table[0])]) + " |")
        
        return "\n".join(markdown_lines)
    
    def _split_by_sections(self, text: str) -> List[tuple]:
        """
        Split text by section headings.
        
        Returns:
            List of (section_title, section_text) tuples
        """
        # Pattern for section headings (numbers with periods or bold text)
        section_pattern = r'^(?:\d+\.?\s+[A-Z][^\n]{3,50}|[A-Z][A-Z\s]{10,50})$'
        
        lines = text.split('\n')
        sections = []
        current_section = "Introduction"
        current_text = []
        
        for line in lines:
            line_stripped = line.strip()
            
            # Check if this is a section heading
            if re.match(section_pattern, line_stripped, re.MULTILINE):
                # Save previous section
                if current_text:
                    sections.append((current_section, '\n'.join(current_text)))
                
                # Start new section
                current_section = line_stripped
                current_text = []
            else:
                current_text.append(line)
        
        # Add final section
        if current_text:
            sections.append((current_section, '\n'.join(current_text)))
        
        return sections
    
    def _extract_section_from_page(self, text: str, table_idx: int) -> str:
        """Extract the section title near a table."""
        lines = text.split('\n')
        
        # Look for heading-like lines
        for line in lines[:20]:  # Check first 20 lines
            line_stripped = line.strip()
            if len(line_stripped) > 10 and len(line_stripped) < 100:
                if any(keyword in line_stripped.lower() for keyword in 
                       ['table', 'periodontitis', 'caries', 'fluoride', 'staging', 'grading']):
                    return line_stripped
        
        return f"Table {table_idx + 1}"
    
    def _extract_topic_tag(self, section_title: str, content: str) -> str:
        """Extract topic tag from section title and content."""
        combined = (section_title + " " + content[:200]).lower()
        
        if any(term in combined for term in ['periodontitis', 'periodontal', 'staging', 'grading']):
            return "periodontitis"
        elif any(term in combined for term in ['caries', 'fluoride', 'cavity', 'decay']):
            return "caries"
        elif any(term in combined for term in ['cost', 'economic', 'burden', 'productivity']):
            return "economics"
        elif any(term in combined for term in ['sugar', 'diet', 'prevention']):
            return "prevention"
        elif any(term in combined for term in ['treatment', 'therapy', 'intervention']):
            return "treatment"
        else:
            return "general"
