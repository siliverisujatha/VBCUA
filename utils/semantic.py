from sentence_transformers import SentenceTransformer, util

# Load Sentence-BERT model
model = SentenceTransformer("all-MiniLM-L6-v2")

def calculate_similarity(student_text, reference_text):
    student_embedding = model.encode(student_text, convert_to_tensor=True)
    reference_embedding = model.encode(reference_text, convert_to_tensor=True)

    similarity = util.cos_sim(student_embedding, reference_embedding)

    return float(similarity[0][0])