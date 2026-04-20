from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_documentation():
    doc = Document()

    # Title
    title = doc.add_heading('Personal Document Chat Assistant', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading('Project Overview: Basic to Advanced', level=1)

    # Basic Level
    doc.add_heading('🟢 Level 1: Basic (Overview)', level=2)
    p = doc.add_paragraph()
    p.add_run('The Personal Document Chat Assistant is a user-friendly application designed to help you interact with your documents using AI. Instead of reading through hundreds of pages, you can simply "talk" to your files.')
    
    doc.add_paragraph('Core Features:', style='List Bullet')
    doc.add_paragraph('Upload PDF and DOCX files securely.', style='List Bullet')
    doc.add_paragraph('Instant search and retrieval from your private data.', style='List Bullet')
    doc.add_paragraph('AI-powered chat interface for natural language questions.', style='List Bullet')

    # Intermediate Level
    doc.add_heading('🟡 Level 2: Intermediate (How it Works)', level=2)
    doc.add_paragraph('The system uses a technique called Retrieval-Augmented Generation (RAG). This involves four main steps:')
    
    doc.add_paragraph('1. Loading: The system reads text from uploaded files.', style='List Number')
    doc.add_paragraph('2. Chunking: Text is broken into smaller pieces (chunks) so the AI can process them efficiently.', style='List Number')
    doc.add_paragraph('3. Embedding: Each chunk is converted into a mathematical representation (vector) of its meaning.', style='List Number')
    doc.add_paragraph('4. Storage: These vectors are stored in ChromaDB, a specialized database for AI data.', style='List Number')

    # Advanced Level
    doc.add_heading('🔴 Level 3: Advanced (Technical Architecture)', level=2)
    
    doc.add_heading('Semantic Search', level=3)
    doc.add_paragraph('Unlike traditional keyword search (which looks for exact words), this system uses semantic search. It finds content based on the "intent" and "context" of your question by comparing vectors in a high-dimensional space.')

    doc.add_heading('Performance Optimization', level=3)
    doc.add_paragraph('To handle large documents, we implemented Batch Processing. Instead of individual database writes, the system processes chunks in parallel and uploads them in blocks, reducing network latency and increasing speed by up to 10x.')

    doc.add_heading('Secure Configuration', level=3)
    doc.add_paragraph('The app uses environment-based configuration (.env) to manage API keys and model parameters. This ensures that sensitive data is never hardcoded and allows easy switching between different LLM providers like OpenAI or OpenRouter.')

    # Folder Structure
    doc.add_heading('Project Structure', level=2)
    table = doc.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Folder/File'
    hdr_cells[1].text = 'Purpose'
    
    struct = [
        ('app/', 'Contains the Streamlit UI and frontend components.'),
        ('core/', 'The engine: includes logic for embeddings, LLM, and retrieval.'),
        ('data/', 'Stores raw documents and the vector database.'),
        ('run.py', 'The main entry point to start the entire system.')
    ]
    
    for folder, purpose in struct:
        row_cells = table.add_row().cells
        row_cells[0].text = folder
        row_cells[1].text = purpose

    # Conclusion
    doc.add_paragraph('\nThis documentation provides a comprehensive view of the system from user interface to the underlying AI pipeline.')

    # Save the document
    file_path = 'Project_Documentation.docx'
    doc.save(file_path)
    print(f"Documentation generated: {file_path}")

if __name__ == "__main__":
    create_documentation()