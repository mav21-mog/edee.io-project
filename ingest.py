from sentence_transformers import SentenceTransformer
import PyPDF2
import pickle

model = SentenceTransformer('all-MiniLM-L6-v2')

def load_pdf(file_path):
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def chunk_text(text, chunk_size=300):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

if __name__ == "__main__":
    text = load_pdf("data/sample.pdf")

    if len(text.strip()) == 0:
        print("❌ PDF has no readable text")
        exit()

    chunks = chunk_text(text)
    embeddings = model.encode(chunks)

    with open("models/data.pkl", "wb") as f:
        pickle.dump((chunks, embeddings), f)

    print("✅ Data processed and stored!")