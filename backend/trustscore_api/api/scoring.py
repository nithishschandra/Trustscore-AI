import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../../ai'))

from services.nlp_service import analyze_sentiment, analyze_text_features
from services.anomaly_service import detect_anomaly

def calculate_trust_score(profile_text):
    """Calculate comprehensive trust score from profile text"""
    
    # Get text features
    features = analyze_text_features(profile_text)
    sentiment_score = features['sentiment_score']
    word_count = features['word_count']
    
    # Detect anomaly
    is_anomaly = detect_anomaly(sentiment_score)
    anomaly_score = 0.0 if is_anomaly else 1.0
    
    # Calculate length score (optimal range: 50-500 words)
    if word_count < 50:
        length_score = word_count / 50
    elif word_count > 500:
        length_score = max(0.5, 1 - (word_count - 500) / 1000)
    else:
        length_score = 1.0
    
    # Weighted trust score calculation
    trust_score = (
        sentiment_score * 0.5 +      # 50% sentiment
        anomaly_score * 0.3 +         # 30% anomaly detection
        length_score * 0.2            # 20% length appropriateness
    )
    
    return {
        'trust_score': round(trust_score, 3),
        'sentiment_score': sentiment_score,
        'anomaly_score': anomaly_score,
        'length_score': round(length_score, 3),
        'word_count': word_count,
        'is_anomaly': is_anomaly
    }

def get_score_breakdown(profile_text):
    """Get detailed breakdown of trust score components"""
    
    scores = calculate_trust_score(profile_text)
    
    breakdown = {
        'overall_score': scores['trust_score'],
        'components': {
            'sentiment': {
                'score': scores['sentiment_score'],
                'weight': 0.5,
                'contribution': round(scores['sentiment_score'] * 0.5, 3),
                'description': 'Positive sentiment indicates trustworthy content'
            },
            'anomaly_detection': {
                'score': scores['anomaly_score'],
                'weight': 0.3,
                'contribution': round(scores['anomaly_score'] * 0.3, 3),
                'description': 'Detects unusual patterns in the text',
                'is_anomaly': scores['is_anomaly']
            },
            'length_appropriateness': {
                'score': scores['length_score'],
                'weight': 0.2,
                'contribution': round(scores['length_score'] * 0.2, 3),
                'description': 'Optimal length: 50-500 words',
                'word_count': scores['word_count']
            }
        },
        'recommendations': get_recommendations(scores)
    }
    
    return breakdown

def get_recommendations(scores):
    """Generate recommendations based on scores"""
    recommendations = []
    
    if scores['sentiment_score'] < 0.5:
        recommendations.append('Consider using more positive language')
    
    if scores['is_anomaly']:
        recommendations.append('Text pattern appears unusual, review for authenticity')
    
    if scores['word_count'] < 50:
        recommendations.append('Add more details to improve trust score')
    elif scores['word_count'] > 500:
        recommendations.append('Consider making the profile more concise')
    
    if scores['trust_score'] >= 0.8:
        recommendations.append('Excellent trust score!')
    
    return recommendations
