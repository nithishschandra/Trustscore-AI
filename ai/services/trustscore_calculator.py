"""
TrustScore Weighted Scoring System

Components:
- Profile Authenticity (30%)
- Skill Consistency (25%)
- Content Quality (20%)
- AI Probability Risk (15%)
- Behavioral Patterns (10%)
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from nlp_service import analyze_sentiment, analyze_text_features
from skill_extraction import analyze_skills
from ai_detection import detect_ai_text
from topic_modeling import analyze_topic_domain

def calculate_profile_authenticity(text, claimed_domain=None):
    """
    Calculate profile authenticity score (0-1)
    Factors: text length, sentiment, domain alignment
    """
    features = analyze_text_features(text)
    word_count = features['word_count']
    sentiment = features['sentiment_score']
    
    # Length score (optimal: 50-500 words)
    if word_count < 50:
        length_score = word_count / 50
    elif word_count > 500:
        length_score = max(0.5, 1 - (word_count - 500) / 1000)
    else:
        length_score = 1.0
    
    # Sentiment score (positive sentiment indicates authenticity)
    sentiment_score = sentiment
    
    # Domain alignment score
    domain_score = 1.0
    if claimed_domain:
        domain_result = analyze_topic_domain(text, claimed_domain)
        mismatch = domain_result.get('mismatch_percentage', 0)
        domain_score = max(0, 1 - (mismatch / 100))
    
    # Weighted authenticity score
    authenticity = (
        length_score * 0.3 +
        sentiment_score * 0.3 +
        domain_score * 0.4
    )
    
    return {
        'score': round(authenticity, 3),
        'length_score': round(length_score, 3),
        'sentiment_score': round(sentiment_score, 3),
        'domain_score': round(domain_score, 3),
        'word_count': word_count
    }

def calculate_skill_consistency(text, claimed_skills=None):
    """
    Calculate skill consistency score (0-1)
    Factors: skill detection, claimed vs detected match
    """
    skill_result = analyze_skills(text)
    detected_skills = skill_result['skills']
    total_detected = skill_result['total_skills']
    
    # Base score from number of skills detected
    if total_detected == 0:
        detection_score = 0.0
    elif total_detected < 3:
        detection_score = 0.4
    elif total_detected < 7:
        detection_score = 0.7
    else:
        detection_score = 1.0
    
    # Average confidence of detected skills
    if detected_skills:
        avg_confidence = sum(s['confidence'] for s in detected_skills) / len(detected_skills)
    else:
        avg_confidence = 0.0
    
    # Claimed skills match score
    match_score = 1.0
    if claimed_skills:
        claimed_set = set(s.lower() for s in claimed_skills)
        detected_set = set(s['skill'].lower() for s in detected_skills)
        
        if claimed_set:
            matches = len(claimed_set & detected_set)
            match_score = matches / len(claimed_set)
    
    # Weighted consistency score
    consistency = (
        detection_score * 0.4 +
        avg_confidence * 0.3 +
        match_score * 0.3
    )
    
    return {
        'score': round(consistency, 3),
        'detection_score': round(detection_score, 3),
        'avg_confidence': round(avg_confidence, 3),
        'match_score': round(match_score, 3),
        'total_skills': total_detected
    }

def calculate_content_quality(text):
    """
    Calculate content quality score (0-1)
    Factors: grammar, structure, coherence
    """
    features = analyze_text_features(text)
    word_count = features['word_count']
    
    # Sentence structure (sentences per 100 words)
    sentences = [s.strip() for s in text.replace('!', '.').replace('?', '.').split('.') if s.strip()]
    sentence_count = len(sentences)
    
    if word_count > 0:
        sentences_per_100 = (sentence_count / word_count) * 100
        # Optimal: 4-8 sentences per 100 words
        if 4 <= sentences_per_100 <= 8:
            structure_score = 1.0
        elif sentences_per_100 < 4:
            structure_score = max(0.5, sentences_per_100 / 4)
        else:
            structure_score = max(0.5, 8 / sentences_per_100)
    else:
        structure_score = 0.0
    
    # Average sentence length (optimal: 15-25 words)
    if sentence_count > 0:
        avg_sentence_length = word_count / sentence_count
        if 15 <= avg_sentence_length <= 25:
            length_quality = 1.0
        elif avg_sentence_length < 15:
            length_quality = max(0.6, avg_sentence_length / 15)
        else:
            length_quality = max(0.6, 25 / avg_sentence_length)
    else:
        length_quality = 0.0
    
    # Vocabulary diversity (unique words / total words)
    words = text.lower().split()
    if words:
        diversity = len(set(words)) / len(words)
    else:
        diversity = 0.0
    
    # Weighted quality score
    quality = (
        structure_score * 0.4 +
        length_quality * 0.3 +
        diversity * 0.3
    )
    
    return {
        'score': round(quality, 3),
        'structure_score': round(structure_score, 3),
        'length_quality': round(length_quality, 3),
        'diversity': round(diversity, 3),
        'sentence_count': sentence_count
    }

def calculate_ai_risk(text):
    """
    Calculate AI probability risk score (0-1)
    Lower AI probability = higher score
    """
    ai_result = detect_ai_text(text)
    ai_probability = ai_result['ai_probability']
    
    # Invert AI probability (lower AI = higher trust)
    risk_score = 1 - ai_probability
    
    return {
        'score': round(risk_score, 3),
        'ai_probability': ai_probability,
        'classification': ai_result['classification'],
        'confidence': ai_result['confidence']
    }

def calculate_behavioral_patterns(text, profile_data=None):
    """
    Calculate behavioral patterns score (0-1)
    Factors: consistency, engagement indicators
    """
    # Text engagement indicators
    words = text.split()
    word_count = len(words)
    
    # First-person usage (indicates personal engagement)
    first_person = ['i', 'my', 'me', 'mine', 'myself']
    first_person_count = sum(1 for word in words if word.lower() in first_person)
    first_person_ratio = first_person_count / word_count if word_count > 0 else 0
    
    # Optimal first-person usage: 5-15%
    if 0.05 <= first_person_ratio <= 0.15:
        engagement_score = 1.0
    elif first_person_ratio < 0.05:
        engagement_score = max(0.5, first_person_ratio / 0.05)
    else:
        engagement_score = max(0.5, 0.15 / first_person_ratio)
    
    # Action verbs (indicates active voice)
    action_verbs = ['develop', 'build', 'create', 'design', 'implement', 'manage', 
                    'lead', 'analyze', 'optimize', 'solve', 'improve', 'deliver']
    action_count = sum(1 for word in words if word.lower() in action_verbs)
    action_ratio = action_count / word_count if word_count > 0 else 0
    action_score = min(1.0, action_ratio * 20)  # Scale up
    
    # Specificity (numbers and specific terms)
    numbers = sum(1 for word in words if any(c.isdigit() for c in word))
    specificity_score = min(1.0, numbers / 5)  # At least 5 numbers is good
    
    # Weighted behavioral score
    behavioral = (
        engagement_score * 0.4 +
        action_score * 0.3 +
        specificity_score * 0.3
    )
    
    return {
        'score': round(behavioral, 3),
        'engagement_score': round(engagement_score, 3),
        'action_score': round(action_score, 3),
        'specificity_score': round(specificity_score, 3),
        'first_person_ratio': round(first_person_ratio, 3)
    }

def calculate_trustscore(text, claimed_domain=None, claimed_skills=None, profile_data=None):
    """
    Calculate comprehensive TrustScore with weighted components
    
    Args:
        text: Profile text to analyze
        claimed_domain: User's claimed professional domain
        claimed_skills: List of user's claimed skills
        profile_data: Additional profile metadata
    
    Returns:
        Dictionary with final score and detailed breakdown
    """
    
    if len(text.strip()) < 20:
        return {
            'final_score': 0.0,
            'grade': 'F',
            'error': 'Text too short for analysis (minimum 20 characters)'
        }
    
    # Calculate component scores
    authenticity = calculate_profile_authenticity(text, claimed_domain)
    skill_consistency = calculate_skill_consistency(text, claimed_skills)
    content_quality = calculate_content_quality(text)
    ai_risk = calculate_ai_risk(text)
    behavioral = calculate_behavioral_patterns(text, profile_data)
    
    # Weighted final score
    weights = {
        'profile_authenticity': 0.30,
        'skill_consistency': 0.25,
        'content_quality': 0.20,
        'ai_risk': 0.15,
        'behavioral_patterns': 0.10
    }
    
    final_score = (
        authenticity['score'] * weights['profile_authenticity'] +
        skill_consistency['score'] * weights['skill_consistency'] +
        content_quality['score'] * weights['content_quality'] +
        ai_risk['score'] * weights['ai_risk'] +
        behavioral['score'] * weights['behavioral_patterns']
    )
    
    # Grade assignment
    if final_score >= 0.9:
        grade = 'A+'
    elif final_score >= 0.85:
        grade = 'A'
    elif final_score >= 0.8:
        grade = 'A-'
    elif final_score >= 0.75:
        grade = 'B+'
    elif final_score >= 0.7:
        grade = 'B'
    elif final_score >= 0.65:
        grade = 'B-'
    elif final_score >= 0.6:
        grade = 'C+'
    elif final_score >= 0.55:
        grade = 'C'
    elif final_score >= 0.5:
        grade = 'C-'
    elif final_score >= 0.4:
        grade = 'D'
    else:
        grade = 'F'
    
    # Risk level
    if final_score >= 0.8:
        risk_level = 'Low'
    elif final_score >= 0.6:
        risk_level = 'Medium'
    else:
        risk_level = 'High'
    
    # Recommendations
    recommendations = []
    if authenticity['score'] < 0.7:
        recommendations.append('Improve profile completeness and domain alignment')
    if skill_consistency['score'] < 0.7:
        recommendations.append('Add more specific technical skills and examples')
    if content_quality['score'] < 0.7:
        recommendations.append('Enhance writing quality and structure')
    if ai_risk['score'] < 0.7:
        recommendations.append('Content appears AI-generated, add personal touch')
    if behavioral['score'] < 0.7:
        recommendations.append('Use more active voice and specific examples')
    
    if not recommendations:
        recommendations.append('Excellent profile! Maintain current quality.')
    
    return {
        'final_score': round(final_score, 3),
        'grade': grade,
        'risk_level': risk_level,
        'components': {
            'profile_authenticity': {
                'score': authenticity['score'],
                'weight': weights['profile_authenticity'],
                'contribution': round(authenticity['score'] * weights['profile_authenticity'], 3),
                'details': authenticity
            },
            'skill_consistency': {
                'score': skill_consistency['score'],
                'weight': weights['skill_consistency'],
                'contribution': round(skill_consistency['score'] * weights['skill_consistency'], 3),
                'details': skill_consistency
            },
            'content_quality': {
                'score': content_quality['score'],
                'weight': weights['content_quality'],
                'contribution': round(content_quality['score'] * weights['content_quality'], 3),
                'details': content_quality
            },
            'ai_risk': {
                'score': ai_risk['score'],
                'weight': weights['ai_risk'],
                'contribution': round(ai_risk['score'] * weights['ai_risk'], 3),
                'details': ai_risk
            },
            'behavioral_patterns': {
                'score': behavioral['score'],
                'weight': weights['behavioral_patterns'],
                'contribution': round(behavioral['score'] * weights['behavioral_patterns'], 3),
                'details': behavioral
            }
        },
        'recommendations': recommendations
    }
