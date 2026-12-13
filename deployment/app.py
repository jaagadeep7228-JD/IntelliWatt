
import os
import pandas as pd
import gradio as gr
import calculator

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "IntelliWatt_Knowledge_Base.csv")

# Load knowledge base
knowledge_df = pd.read_csv(CSV_PATH)

# Lightweight TF-IDF retrieval
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    max_features=30000,
    stop_words="english",
    sublinear_tf=True
)

question_vectors = vectorizer.fit_transform(
    knowledge_df["enhanced_prompt"].astype(str)
)

print("INTELLIWATT LIGHTWEIGHT HYBRID SYSTEM LOADED")
print("Knowledge records:", len(knowledge_df))
print("TF-IDF features:", len(vectorizer.get_feature_names_out()))


def retrieve_knowledge(question):
    query_vector = vectorizer.transform([question])
    scores = cosine_similarity(query_vector, question_vectors)[0]

    best_index = int(scores.argmax())
    confidence = float(scores[best_index])

    answer = knowledge_df.iloc[best_index]["enhanced_completion"]
    matched_question = knowledge_df.iloc[best_index]["enhanced_prompt"]

    return answer, confidence, matched_question


def intelliwatt_answer(question):
    if not question or not question.strip():
        return "Please enter an electrical engineering question."

    # First: Calculation engine
    calculation = calculator.calculate(question)

    if calculation is not None:
        return "### Calculation Result\n\n" + calculation

    # Second: Knowledge retrieval
    answer, confidence, matched_question = retrieve_knowledge(question)

    if confidence < 0.15:
        return (
            "I could not find a sufficiently reliable answer "
            "in the knowledge base.\n\n"
            f"TF-IDF match score: {confidence:.4f}"
        )

    return (
        f"{answer}\n\n"
        f"**TF-IDF match score:** {confidence:.4f}\n\n"
        f"**Matched question:** {matched_question}"
    )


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
