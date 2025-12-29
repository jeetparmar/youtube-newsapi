from transformers import pipeline

def load_summarizer():
    return pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text(text, max_chunk=1000):
    summarizer = load_summarizer()
    if len(text) <= max_chunk:
        return summarizer(text, max_length=150, min_length=30, do_sample=False)[0]['summary_text']
    
    # chunk large transcripts
    chunks = [text[i:i+max_chunk] for i in range(0, len(text), max_chunk)]
    summary = ''
    for chunk in chunks:
        partial = summarizer(chunk, max_length=150, min_length=30, do_sample=False)[0]['summary_text']
        summary += partial + ' '
    return summary.strip()
