# DNA & Document Visualizer

## Overview

A Streamlit-based web application for analyzing and visualizing DNA sequence data and document files. The application supports multiple file formats including FASTA, FASTQ (DNA sequences), PDF, CSV, and TXT files. It provides interactive visualizations using Plotly and bioinformatics analysis using BioPython.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit - chosen for rapid prototyping of data science applications with minimal frontend code
- **Visualization**: Plotly Express for interactive charts and graphs
- **Layout**: Wide layout configuration for better data visualization display

### Data Processing
- **DNA Sequence Analysis**: BioPython (SeqIO) for parsing FASTA and FASTQ formats
- **Document Processing**: PyPDF2 for PDF file handling
- **Data Analysis**: Pandas for CSV and tabular data processing

### File Handling Pattern
- File type detection based on extension
- Format-specific parsing logic with appropriate error handling
- In-memory processing using io.StringIO for text-based files

### Key Features
- Multi-format file upload support
- DNA sequence metrics (length, GC content, base composition)
- Interactive record selection for multi-sequence files
- Two-column layout for metrics and visualizations

## External Dependencies

### Python Libraries
- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **plotly**: Interactive visualization library
- **PyPDF2**: PDF file reading and parsing
- **biopython**: Bioinformatics tools for DNA sequence analysis

### No External Services
- Application runs entirely client-side with no database or API dependencies
- All processing happens in-memory on uploaded files