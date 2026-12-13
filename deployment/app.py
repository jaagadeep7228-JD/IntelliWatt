
import os
import numpy as np
import pandas as pd
import gradio as gr
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import calculator

# Load knowledge base
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_PATH = os.path.join(BASE_DIR, "IntelliWatt_Knowledge_Base.csv")
EMBEDDINGS_PATH = os.path.join(BASE_DIR, "IntelliWatt_Embeddings.npy")

knowledge_df = pd.read_csv(CSV_PATH)
knowledge_embeddings = np.load(EMBEDDINGS_PATH)

# Load embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Verify data
if len(knowledge_df) != len(knowledge_embeddings):
    raise ValueError("Knowledge base and embeddings do not match.")

if knowledge_embeddings.shape[1] != 384:
    raise ValueError("Unexpected embedding dimensions.")

print("INTELLIWATT HYBRID SYSTEM LOADED")
print("Knowledge records:", len(knowledge_df))
print("Embedding shape:", knowledge_embeddings.shape)


def retrieve_knowledge(question):
    query_embedding = model.encode([question])
    scores = cosine_similarity(query_embedding, knowledge_embeddings)[0]

    best_index = int(np.argmax(scores))
    confidence = float(scores[best_index])

    answer = knowledge_df.iloc[best_index]["enhanced_completion"]
    matched_question = knowledge_df.iloc[best_index]["enhanced_prompt"]

    return answer, confidence, matched_question


def intelliwatt_answer(question):
    if not question or not question.strip():
        return "Please enter an electrical engineering question."

    # First: Try the calculation engine
    calculation = calculator.calculate(question)

    if calculation is not None:
        return "### Calculation Result\n\n" + calculation

    # Second: Use knowledge retrieval
    answer, confidence, matched_question = retrieve_knowledge(question)

    if confidence < 0.65:
        return (
            "I could not find a sufficiently reliable answer "
            "in the knowledge base.\n\n"
            f"Retrieval confidence: {confidence:.4f}"
        )

    return (
        f"{answer}\n\n"
        f"**Retrieval confidence:** {confidence:.4f}\n\n"
        f"**Matched question:** {matched_question}"
    )


# Create Gradio interface
demo = gr.Interface(
    fn=intelliwatt_answer,
    inputs=gr.Textbox(
        label="Ask IntelliWatt",
        placeholder="Enter an electrical engineering question..."
    ),
    outputs=gr.Markdown(label="IntelliWatt Answer"),
    title="⚡ IntelliWatt",
    description="Industrial Electrical Engineering Assistant"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
