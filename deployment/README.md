
# IntelliWatt ⚡

### Industrial Electrical Engineering Assistant

IntelliWatt is an AI-powered assistant designed to answer industrial electrical engineering questions and solve numerical problems.

## Features

- Electrical engineering numerical calculations.
- Semantic retrieval from an electrical engineering knowledge base.
- Transformer and electrical machine theory answers.
- Synchronous speed, slip and rotor frequency calculations.
- Transformer voltage and efficiency calculations.
- Three-phase power and current calculations.
- Ohm's law and electrical power calculations.
- Confidence-based answer filtering.

## Architecture

1. User enters an electrical engineering question.
2. The calculation engine checks whether it can solve the question.
3. If it cannot, the semantic retrieval engine searches the knowledge base.
4. The application returns the answer through a Gradio interface.

## Dataset

- 1,173 question-answer records.
- Embeddings generated using all-MiniLM-L6-v2.
- Embedding dimensions: 384.

## Technology Stack

- Python
- Gradio
- Sentence Transformers
- Scikit-learn
- NumPy
- Pandas

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
