# AI-Powered Resume Matcher

This project is an AI-powered resume screening tool that evaluates resumes against job descriptions. It provides a match score and a recruiter-style justification for the candidate's suitability.

## Features

- **PDF Resume Parsing**: Extracts text from uploaded PDF resumes.
- **Semantic Matching**: Uses a pre-trained Sentence Transformer model to calculate a match score between the resume and job description.
- **LLM-Based Justification**: Generates a recruiter-style justification using OpenAI's API.

## Project Structure
- .env # Environment variables (API keys) 
- backend.py # Core logic for text extraction, scoring, and justification 
- main.py # Streamlit app for user interaction 
- requirements.txt # Python dependencies 
- pycache/ # Compiled Python files (ignored in Git)


## Installation

1. Clone the repository:
   ```sh
   git clone https://github.com/krish341360/ResumeMatcher.git
   cd ResumeMatcher

2. Create a virtual environment and activate it:

    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies:

    pip install -r requirements.txt

4. Set up the .env file with your API key:

    PERPLEXITY_API_KEY="Your Perplexity API Key"


Usage
Run the Streamlit app:

    streamlit run main.py

Open the app in your browser at http://localhost:8501.

Upload a PDF resume and paste a job description to evaluate the candidate.


How It Works

- Text Extraction: The extract_text function in backend.py extracts text from the uploaded PDF.
- Match Score: The match_score function calculates a semantic similarity score using the all-MiniLM-L6-v2 model.
- Justification: The get_justification function generates a recruiter-style explanation using OpenAI's API.
- Requirements
Python 3.8+
Dependencies listed in requirements.txt
Environment Variables

The project uses the following environment variable:

PERPLEXITY_API_KEY: Your API key for the OpenAI-based justification.

- License
This project is licensed under the MIT License. See the LICENSE file for details.

- Acknowledgments
Streamlit for the web app framework.
Sentence Transformers for semantic similarity scoring.
OpenAI for LLM-based justification.
PyMuPDF for PDF text extraction.