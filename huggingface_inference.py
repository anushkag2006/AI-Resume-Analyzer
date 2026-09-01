from transformers import pipeline
generator = pipeline('text-generation', model='gpt2')  # or 'google/flan-t5-base'

def generate_advice(feedback):
    prompt = f"Based on the following feedback, give 3 improvement tips:\n{feedback}"
    result = generator(prompt, max_length=150, num_return_sequences=1)
    return result[0]['generated_text']