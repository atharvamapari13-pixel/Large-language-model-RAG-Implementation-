from transformers import AutoTokenizer, AutoModelForCausalLM

# Load the pre-trained model and tokenizer
model_name = "distilgpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Input sentence
input_sentence = "I Love AI"

# Tokenize the input sentence
inputs = tokenizer(
    input_sentence,
    return_tensors="pt"  # Use "pt" for PyTorch tensors
)

# Extract the token IDs
token_ids = inputs["input_ids"]

# Get the input embedding layer from the model
embedding_layer = model.get_input_embeddings()

# Get the embedding vectors for the token IDs
embedding = embedding_layer(token_ids)

# Print the results
print("Input Sentence:", input_sentence)
print("Token IDs:")
print(token_ids)
print("Embedding Shape:", embedding.shape)

# Print the first token embedding
print("First Token Embedding:", embedding[0, 0])