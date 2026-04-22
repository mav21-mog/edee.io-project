from endee import Endee

# Initialize Endee
client = Endee()

COLLECTION_NAME = "documents"

def setup_collection():
    # Endee may auto-handle collections, so we keep this simple
    print("Endee ready")