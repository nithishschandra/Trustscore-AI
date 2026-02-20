from transformers import AutoTokenizer, AutoModel
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import torch
import numpy as np
from collections import Counter

# Initialize BERT model for embeddings
tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
model = AutoModel.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")

# Domain keywords database
DOMAIN_KEYWORDS = {
    'software_engineering': ['software', 'programming', 'code', 'development', 'engineer', 'developer', 'application', 'system', 'algorithm', 'debugging'],
    'data_science': ['data', 'analytics', 'machine learning', 'statistics', 'model', 'prediction', 'dataset', 'analysis', 'visualization', 'insights'],
    'web_development': ['web', 'frontend', 'backend', 'html', 'css', 'javascript', 'react', 'api', 'website', 'responsive'],
    'devops': ['devops', 'deployment', 'ci/cd', 'docker', 'kubernetes', 'infrastructure', 'automation', 'pipeline', 'cloud', 'monitoring'],
    'mobile_development': ['mobile', 'android', 'ios', 'app', 'swift', 'kotlin', 'react native', 'flutter', 'smartphone', 'tablet'],
    'cybersecurity': ['security', 'encryption', 'vulnerability', 'penetration', 'firewall', 'authentication', 'threat', 'malware', 'compliance', 'privacy'],
    'database': ['database', 'sql', 'nosql', 'query', 'schema', 'postgresql', 'mongodb', 'data modeling', 'indexing', 'transactions'],
    'ai_ml': ['artificial intelligence', 'deep learning', 'neural network', 'nlp', 'computer vision', 'tensorflow', 'pytorch', 'training', 'inference', 'model'],
    'project_management': ['project', 'agile', 'scrum', 'management', 'planning', 'stakeholder', 'delivery', 'timeline', 'budget', 'coordination'],
    'ui_ux': ['design', 'user experience', 'interface', 'usability', 'wireframe', 'prototype', 'user research', 'interaction', 'visual', 'accessibility']
}

def get_bert_embedding(text):
    """Get BERT embedding for text"""
    encoded = tokenizer(text, padding=True, truncation=True, return_tensors='pt', max_length=512)
    with torch.no_grad():
        outputs = model(**encoded)
    embedding = outputs.last_hidden_state.mean(dim=1).squeeze().numpy()
    return embedding

def extract_topics_lda(text, n_topics=3):
    """Extract topics using LDA"""
    sentences = [s.strip() for s in text.replace('!', '.').replace('?', '.').split('.') if len(s.strip()) > 10]
    
    if len(sentences) < 2:
        sentences = [text]
    
    vectorizer = CountVectorizer(max_features=100, stop_words='english', min_df=1)
    doc_term_matrix = vectorizer.fit_transform(sentences)
    
    n_topics = min(n_topics, len(sentences), doc_term_matrix.shape[1])
    if n_topics < 1:
        return [], []
    
    lda = LatentDirichletAllocation(n_components=n_topics, random_state=42, max_iter=10)
    lda.fit(doc_term_matrix)
    
    feature_names = vectorizer.get_feature_names_out()
    topics = []
    
    for topic_idx, topic in enumerate(lda.components_):
        top_indices = topic.argsort()[-5:][::-1]
        top_words = [feature_names[i] for i in top_indices if i < len(feature_names)]
        topics.append(top_words)
    
    return topics, feature_names

def detect_domain_from_text(text):
    """Detect domain from text using keyword matching and embeddings"""
    text_lower = text.lower()
    
    # Keyword-based detection
    domain_scores = {}
    for domain, keywords in DOMAIN_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in text_lower)
        domain_scores[domain] = score
    
    # Get top domains by keyword match
    keyword_domains = sorted(domain_scores.items(), key=lambda x: x[1], reverse=True)
    
    # BERT embedding similarity
    text_embedding = get_bert_embedding(text[:512])
    
    embedding_scores = {}
    for domain, keywords in DOMAIN_KEYWORDS.items():
        domain_text = ' '.join(keywords)
        domain_embedding = get_bert_embedding(domain_text)
        similarity = cosine_similarity([text_embedding], [domain_embedding])[0][0]
        embedding_scores[domain] = similarity
    
    # Combine scores
    combined_scores = {}
    for domain in DOMAIN_KEYWORDS.keys():
        keyword_score = domain_scores[domain] / max(sum(domain_scores.values()), 1)
        embedding_score = embedding_scores[domain]
        combined_scores[domain] = (keyword_score * 0.4 + embedding_score * 0.6)
    
    # Get top domains
    sorted_domains = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)
    
    detected_domains = []
    for domain, score in sorted_domains[:3]:
        if score > 0.1:
            detected_domains.append({
                'domain': domain.replace('_', ' ').title(),
                'confidence': round(score, 3),
                'keyword_matches': domain_scores[domain]
            })
    
    return detected_domains

def compare_domains(claimed_domain, detected_domains):
    """Compare claimed domain with detected domains"""
    claimed_lower = claimed_domain.lower().replace(' ', '_')
    
    # Check if claimed domain exists in our database
    if claimed_lower not in DOMAIN_KEYWORDS:
        # Try fuzzy matching
        claimed_embedding = get_bert_embedding(claimed_domain)
        best_match = None
        best_score = 0
        
        for domain in DOMAIN_KEYWORDS.keys():
            domain_text = domain.replace('_', ' ')
            domain_embedding = get_bert_embedding(domain_text)
            similarity = cosine_similarity([claimed_embedding], [domain_embedding])[0][0]
            if similarity > best_score:
                best_score = similarity
                best_match = domain
        
        if best_score > 0.5:
            claimed_lower = best_match
    
    # Find claimed domain in detected domains
    match_found = False
    match_confidence = 0.0
    match_rank = -1
    
    for idx, detected in enumerate(detected_domains):
        detected_key = detected['domain'].lower().replace(' ', '_')
        if detected_key == claimed_lower or claimed_lower in detected_key or detected_key in claimed_lower:
            match_found = True
            match_confidence = detected['confidence']
            match_rank = idx + 1
            break
    
    # Calculate mismatch percentage
    if match_found:
        mismatch_percentage = (1 - match_confidence) * 100
    else:
        mismatch_percentage = 100.0
    
    return {
        'match_found': match_found,
        'match_confidence': match_confidence,
        'match_rank': match_rank,
        'mismatch_percentage': round(mismatch_percentage, 1)
    }

def analyze_topic_domain(text, claimed_domain=None):
    """Complete topic and domain analysis"""
    
    # Extract topics using LDA
    topics, feature_names = extract_topics_lda(text)
    
    # Detect domains
    detected_domains = detect_domain_from_text(text)
    
    # Primary domain
    primary_domain = detected_domains[0] if detected_domains else {
        'domain': 'Unknown',
        'confidence': 0.0,
        'keyword_matches': 0
    }
    
    result = {
        'topics': topics,
        'detected_domains': detected_domains,
        'primary_domain': primary_domain['domain'],
        'primary_confidence': primary_domain['confidence']
    }
    
    # Compare with claimed domain if provided
    if claimed_domain:
        comparison = compare_domains(claimed_domain, detected_domains)
        result['claimed_domain'] = claimed_domain
        result['domain_comparison'] = comparison
        result['mismatch_percentage'] = comparison['mismatch_percentage']
        
        # Add interpretation
        if comparison['mismatch_percentage'] < 20:
            result['interpretation'] = 'Strong match - claimed domain aligns well with content'
        elif comparison['mismatch_percentage'] < 50:
            result['interpretation'] = 'Moderate match - some alignment with claimed domain'
        elif comparison['mismatch_percentage'] < 80:
            result['interpretation'] = 'Weak match - limited alignment with claimed domain'
        else:
            result['interpretation'] = 'No match - content does not align with claimed domain'
    
    return result

def get_domain_suggestions(text):
    """Get domain suggestions based on text content"""
    detected_domains = detect_domain_from_text(text)
    
    suggestions = []
    for domain in detected_domains:
        if domain['confidence'] > 0.2:
            suggestions.append(domain['domain'])
    
    return suggestions
