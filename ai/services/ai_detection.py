from transformers import GPT2LMHeadModel, GPT2TokenizerFast
import torch
import numpy as np
from collections import Counter
import math

# Load GPT-2 model for perplexity calculation
model = GPT2LMHeadModel.from_pretrained('gpt2')
tokenizer = GPT2TokenizerFast.from_pretrained('gpt2')
model.eval()

def calculate_perplexity(text):
    """Calculate perplexity score - lower perplexity suggests AI-generated text"""
    encodings = tokenizer(text, return_tensors='pt', truncation=True, max_length=512)
    
    with torch.no_grad():
        outputs = model(**encodings, labels=encodings['input_ids'])
        loss = outputs.loss
        perplexity = torch.exp(loss).item()
    
    return perplexity

def calculate_repetition_score(text):
    """Calculate repetition patterns - higher repetition suggests AI text"""
    words = text.lower().split()
    
    if len(words) < 10:
        return 0.0
    
    # N-gram repetition (bigrams and trigrams)
    bigrams = [' '.join(words[i:i+2]) for i in range(len(words)-1)]
    trigrams = [' '.join(words[i:i+3]) for i in range(len(words)-2)]
    
    # Calculate repetition ratios
    bigram_repetition = 1 - (len(set(bigrams)) / len(bigrams)) if bigrams else 0
    trigram_repetition = 1 - (len(set(trigrams)) / len(trigrams)) if trigrams else 0
    
    # Consecutive word repetition
    consecutive_repeats = sum(1 for i in range(len(words)-1) if words[i] == words[i+1])
    consecutive_score = consecutive_repeats / len(words)
    
    # Combined repetition score
    repetition_score = (bigram_repetition * 0.4 + trigram_repetition * 0.4 + consecutive_score * 0.2)
    
    return min(repetition_score * 2, 1.0)  # Scale to 0-1

def calculate_entropy(text):
    """Calculate text entropy - lower entropy suggests AI-generated text"""
    words = text.lower().split()
    
    if len(words) < 5:
        return 1.0
    
    # Word-level entropy
    word_counts = Counter(words)
    total_words = len(words)
    
    word_entropy = -sum((count/total_words) * math.log2(count/total_words) 
                        for count in word_counts.values())
    
    # Normalize by maximum possible entropy
    max_entropy = math.log2(total_words)
    normalized_entropy = word_entropy / max_entropy if max_entropy > 0 else 0
    
    # Character-level entropy
    chars = list(text.lower())
    char_counts = Counter(chars)
    total_chars = len(chars)
    
    char_entropy = -sum((count/total_chars) * math.log2(count/total_chars) 
                        for count in char_counts.values())
    
    max_char_entropy = math.log2(total_chars)
    normalized_char_entropy = char_entropy / max_char_entropy if max_char_entropy > 0 else 0
    
    # Combined entropy (lower = more AI-like)
    combined_entropy = (normalized_entropy * 0.6 + normalized_char_entropy * 0.4)
    
    return combined_entropy

def calculate_burstiness(text):
    """Calculate burstiness - AI text tends to be less bursty"""
    words = text.lower().split()
    
    if len(words) < 10:
        return 0.5
    
    # Sentence length variance
    sentences = [s.strip() for s in text.replace('!', '.').replace('?', '.').split('.') if s.strip()]
    
    if len(sentences) < 2:
        return 0.5
    
    sentence_lengths = [len(s.split()) for s in sentences]
    mean_length = np.mean(sentence_lengths)
    std_length = np.std(sentence_lengths)
    
    # Coefficient of variation (lower = less bursty = more AI-like)
    cv = std_length / mean_length if mean_length > 0 else 0
    
    # Normalize (typical human text has CV around 0.5-1.0)
    burstiness = min(cv / 1.0, 1.0)
    
    return burstiness

def detect_ai_text(text):
    """
    Detect probability of AI-generated text
    Returns score between 0 (human) and 1 (AI)
    """
    if len(text.strip()) < 20:
        return {
            'ai_probability': 0.0,
            'confidence': 'low',
            'reason': 'Text too short for analysis'
        }
    
    # Calculate individual metrics
    perplexity = calculate_perplexity(text)
    repetition = calculate_repetition_score(text)
    entropy = calculate_entropy(text)
    burstiness = calculate_burstiness(text)
    
    # Perplexity scoring (lower perplexity = more AI-like)
    # Typical ranges: Human 50-500, AI 20-100
    perplexity_score = 1.0 - min(max((perplexity - 20) / 200, 0), 1.0)
    
    # Entropy scoring (lower entropy = more AI-like)
    entropy_score = 1.0 - entropy
    
    # Burstiness scoring (lower burstiness = more AI-like)
    burstiness_score = 1.0 - burstiness
    
    # Weighted combination
    ai_probability = (
        perplexity_score * 0.40 +    # 40% weight on perplexity
        repetition * 0.25 +           # 25% weight on repetition
        entropy_score * 0.20 +        # 20% weight on entropy
        burstiness_score * 0.15       # 15% weight on burstiness
    )
    
    # Determine confidence level
    if ai_probability > 0.7:
        confidence = 'high'
        classification = 'AI-generated'
    elif ai_probability > 0.5:
        confidence = 'medium'
        classification = 'Likely AI-generated'
    elif ai_probability > 0.3:
        confidence = 'medium'
        classification = 'Possibly human-written'
    else:
        confidence = 'high'
        classification = 'Human-written'
    
    return {
        'ai_probability': round(ai_probability, 3),
        'classification': classification,
        'confidence': confidence,
        'metrics': {
            'perplexity': round(perplexity, 2),
            'perplexity_score': round(perplexity_score, 3),
            'repetition_score': round(repetition, 3),
            'entropy': round(entropy, 3),
            'entropy_score': round(entropy_score, 3),
            'burstiness': round(burstiness, 3),
            'burstiness_score': round(burstiness_score, 3)
        }
    }

def batch_detect(texts):
    """Detect AI probability for multiple texts"""
    return [detect_ai_text(text) for text in texts]
