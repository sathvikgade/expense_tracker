"""
================================================================================
MINI-PROJECT 4: Automatic Extractive Text Summarizer
File: nlp_text_summarizer.py
================================================================================
Features:
- Summarizes long paragraphs/articles into 3 key sentences using TF-IDF sentence scoring.
- Calculates document word count reduction percentage.
- Identifies top 5 key topics/keywords in the document.
"""

import re
import math
from collections import Counter

STOP_WORDS = set([
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are", "aren't",
    "as", "at", "be", "because", "been", "before", "being", "below", "between", "both", "but", "by", "can't",
    "cannot", "could", "couldn't", "did", "didn't", "do", "does", "doesn't", "doing", "don't", "down", "during",
    "each", "few", "for", "from", "further", "had", "hadn't", "has", "hasn't", "have", "haven't", "having", "he",
    "he'd", "he'll", "he's", "her", "here", "here's", "hers", "herself", "him", "himself", "his", "how", "how's",
    "i", "i'd", "i'll", "i'm", "i've", "if", "in", "into", "is", "isn't", "it", "it's", "its", "itself", "let's",
    "me", "more", "most", "mustn't", "my", "myself", "no", "nor", "not", "of", "off", "on", "once", "only", "or",
    "other", "ought", "our", "ours", "ourselves", "out", "over", "own", "same", "shan't", "she", "she'd", "she'll",
    "she's", "should", "shouldn't", "so", "some", "such", "than", "that", "that's", "the", "their", "theirs", "them",
    "themselves", "then", "there", "there's", "these", "they", "they'd", "they'll", "they're", "they've", "this",
    "those", "through", "to", "too", "under", "until", "up", "very", "was", "wasn't", "we", "we'd", "we'll", "we're",
    "we've", "were", "weren't", "what", "what's", "when", "when's", "where", "where's", "which", "while", "who",
    "who's", "whom", "why", "why's", "with", "won't", "would", "wouldn't", "you", "you'd", "you'll", "you're",
    "you've", "your", "yours", "yourself", "yourselves"
])

def summarize_text(raw_text, num_sentences=2):
    # Split sentences
    sentences = [s.strip() for s in re.split(r'(?<=[.!?]) +', raw_text) if len(s.strip()) > 10]
    if not sentences:
        return raw_text, [], 0
        
    words = re.findall(r'\b[a-zA-Z]{3,}\b', raw_text.lower())
    filtered_words = [w for w in words if w not in STOP_WORDS]
    
    word_freq = Counter(filtered_words)
    top_keywords = [word for word, freq in word_freq.most_common(5)]
    
    sentence_scores = {}
    for idx, sentence in enumerate(sentences):
        sentence_words = re.findall(r'\b[a-zA-Z]{3,}\b', sentence.lower())
        score = sum(word_freq[w] for w in sentence_words if w in word_freq)
        sentence_scores[idx] = score / (len(sentence_words) + 1)
        
    ranked_indices = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_sentences]
    ranked_indices.sort()
    
    summary = " ".join([sentences[i] for i in ranked_indices])
    
    orig_count = len(raw_text.split())
    sum_count = len(summary.split())
    reduction = ((orig_count - sum_count) / orig_count * 100) if orig_count > 0 else 0
    
    return summary, top_keywords, reduction

def main():
    sample_text = """
    Artificial Intelligence (AI) is transforming modern technology at an unprecedented pace. 
    Machine learning models allow computers to learn patterns from vast datasets without being explicitly programmed. 
    Natural Language Processing (NLP) enables machines to understand human text and language structure. 
    Cybersecurity platforms use machine learning to detect phishing emails and fake news automatically. 
    As algorithms become more sophisticated, ethical AI practices and data privacy remain essential considerations.
    """
    
    print("==================================================")
    print("   AUTOMATIC NLP TEXT SUMMARIZER & KEYWORD TOOL  ")
    print("==================================================")
    print("\nOriginal Text:")
    print(sample_text.strip())
    
    summary, keywords, reduction = summarize_text(sample_text, num_sentences=2)
    
    print("\n" + "="*50)
    print("                SUMMARY RESULTS                   ")
    print("="*50)
    print("Summary:")
    print(f"\"{summary}\"")
    print("-" * 50)
    print(f"Top Keywords Extracted : {', '.join(keywords)}")
    print(f"Length Reduction       : {reduction:.1f}% reduction")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
