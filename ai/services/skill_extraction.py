from transformers import pipeline, AutoTokenizer, AutoModel
import torch
from sklearn.cluster import KMeans
from collections import Counter
import re

# Initialize models
ner_pipeline = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")
tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
model = AutoModel.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")

# Common technical skills database
TECH_SKILLS = {
    'languages': ['python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'ruby', 'go', 'rust', 'php', 'swift', 'kotlin', 'scala'],
    'frameworks': ['react', 'angular', 'vue', 'django', 'flask', 'spring', 'express', 'fastapi', 'rails', 'laravel', 'nextjs', 'nodejs'],
    'databases': ['postgresql', 'mysql', 'mongodb', 'redis', 'elasticsearch', 'cassandra', 'dynamodb', 'oracle', 'sql'],
    'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins', 'gitlab', 'github'],
    'ml_ai': ['tensorflow', 'pytorch', 'scikit-learn', 'keras', 'pandas', 'numpy', 'opencv', 'nlp', 'machine learning', 'deep learning'],
    'tools': ['git', 'jira', 'confluence', 'postman', 'vscode', 'intellij', 'eclipse']
}

def extract_skills(text):
    """Extract technical skills from text with confidence scores"""
    text_lower = text.lower()
    
    # Extract claimed skills using keyword matching
    claimed_skills = []
    for category, skills in TECH_SKILLS.items():
        for skill in skills:
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                claimed_skills.append({
                    'skill': skill,
                    'category': category,
                    'confidence': 0.95,
                    'method': 'keyword_match'
                })
    
    # Extract entities using NER
    entities = ner_pipeline(text[:512])
    for entity in entities:
        if entity['entity_group'] in ['ORG', 'MISC'] and entity['score'] > 0.7:
            word = entity['word'].lower().strip()
            if len(word) > 2 and not any(s['skill'] == word for s in claimed_skills):
                claimed_skills.append({
                    'skill': word,
                    'category': 'other',
                    'confidence': round(entity['score'], 2),
                    'method': 'ner'
                })
    
    return claimed_skills

def get_embeddings(texts):
    """Get sentence embeddings for clustering"""
    encoded = tokenizer(texts, padding=True, truncation=True, return_tensors='pt', max_length=128)
    with torch.no_grad():
        outputs = model(**encoded)
    embeddings = outputs.last_hidden_state.mean(dim=1)
    return embeddings.numpy()

def cluster_skills(skills, n_clusters=3):
    """Cluster skills by semantic similarity"""
    if len(skills) < n_clusters:
        n_clusters = max(1, len(skills))
    
    skill_names = [s['skill'] for s in skills]
    embeddings = get_embeddings(skill_names)
    
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(embeddings)
    
    # Group skills by cluster
    clustered = {}
    for idx, cluster_id in enumerate(clusters):
        if cluster_id not in clustered:
            clustered[cluster_id] = []
        clustered[cluster_id].append(skills[idx])
    
    return clustered

def analyze_skills(text):
    """Complete skill analysis pipeline"""
    # Extract skills
    skills = extract_skills(text)
    
    if not skills:
        return {
            'total_skills': 0,
            'skills': [],
            'clusters': {},
            'categories': {}
        }
    
    # Remove duplicates
    unique_skills = []
    seen = set()
    for skill in skills:
        if skill['skill'] not in seen:
            unique_skills.append(skill)
            seen.add(skill['skill'])
    
    # Cluster skills
    clusters = cluster_skills(unique_skills) if len(unique_skills) > 1 else {0: unique_skills}
    
    # Category distribution
    categories = Counter(s['category'] for s in unique_skills)
    
    # Sort by confidence
    unique_skills.sort(key=lambda x: x['confidence'], reverse=True)
    
    return {
        'total_skills': len(unique_skills),
        'skills': unique_skills,
        'clusters': {f'cluster_{k}': v for k, v in clusters.items()},
        'categories': dict(categories),
        'top_skills': unique_skills[:10]
    }

def get_skill_confidence(text, skill):
    """Calculate confidence score for a specific skill claim"""
    text_lower = text.lower()
    skill_lower = skill.lower()
    
    # Check for explicit mentions
    if re.search(r'\b' + re.escape(skill_lower) + r'\b', text_lower):
        # Check for experience indicators
        experience_patterns = [
            r'(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience\s*)?(?:in\s*|with\s*)?' + re.escape(skill_lower),
            r'expert\s*(?:in\s*|with\s*)?' + re.escape(skill_lower),
            r'proficient\s*(?:in\s*|with\s*)?' + re.escape(skill_lower),
            r'advanced\s*' + re.escape(skill_lower)
        ]
        
        for pattern in experience_patterns:
            if re.search(pattern, text_lower):
                return 0.95
        
        return 0.85
    
    return 0.0
