from transformers import pipeline

sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def analyze_sentiment(text):
    """Analyze sentiment and return trust score (0-1)"""
    result = sentiment_analyzer(text[:512])[0]
    score = result['score'] if result['label'] == 'POSITIVE' else 1 - result['score']
    return round(score, 3)

def analyze_text_features(text):
    """Extract additional text features"""
    return {
        'length': len(text),
        'word_count': len(text.split()),
        'sentiment_score': analyze_sentiment(text)
    }
