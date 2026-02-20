# Topic Modeling & Domain Detection API

## Overview

Extract dominant topics and detect professional domains using LDA and BERT embeddings. Compare claimed domains with detected domains to identify mismatches.

## Features

- ✅ **Topic Extraction**: LDA-based topic modeling
- ✅ **Domain Detection**: BERT embeddings + keyword matching
- ✅ **Domain Comparison**: Compare claimed vs detected domains
- ✅ **Mismatch Calculation**: Percentage-based mismatch scoring
- ✅ **Multi-Domain Support**: 10+ professional domains

---

## Supported Domains

1. **Software Engineering** - Programming, development, algorithms
2. **Data Science** - Analytics, ML, statistics, insights
3. **Web Development** - Frontend, backend, HTML, CSS, JavaScript
4. **DevOps** - CI/CD, Docker, Kubernetes, automation
5. **Mobile Development** - Android, iOS, React Native, Flutter
6. **Cybersecurity** - Security, encryption, penetration testing
7. **Database** - SQL, NoSQL, data modeling
8. **AI/ML** - Deep learning, neural networks, NLP
9. **Project Management** - Agile, Scrum, planning
10. **UI/UX** - Design, user experience, prototyping

---

## API Endpoints

### 1. Analyze Topics & Domains
**POST** `/api/trustscore/topics/analyze/`

Complete analysis with topic extraction and domain detection.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "I am a senior software engineer with 8 years of experience in building scalable applications. Expert in Python, Java, and system design.",
  "claimed_domain": "Software Engineering"
}
```

**Response:** `200 OK`
```json
{
  "topics": [
    ["software", "engineer", "experience", "building", "applications"],
    ["python", "java", "system", "design", "expert"],
    ["scalable", "senior", "years", "building", "applications"]
  ],
  "detected_domains": [
    {
      "domain": "Software Engineering",
      "confidence": 0.856,
      "keyword_matches": 8
    },
    {
      "domain": "Web Development",
      "confidence": 0.423,
      "keyword_matches": 2
    },
    {
      "domain": "Data Science",
      "confidence": 0.312,
      "keyword_matches": 1
    }
  ],
  "primary_domain": "Software Engineering",
  "primary_confidence": 0.856,
  "claimed_domain": "Software Engineering",
  "domain_comparison": {
    "match_found": true,
    "match_confidence": 0.856,
    "match_rank": 1,
    "mismatch_percentage": 14.4
  },
  "mismatch_percentage": 14.4,
  "interpretation": "Strong match - claimed domain aligns well with content"
}
```

---

### 2. Detect Domain Only
**POST** `/api/trustscore/topics/detect-domain/`

Quick domain detection without topic analysis.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "DevOps engineer with CI/CD and Docker experience"
}
```

**Response:** `200 OK`
```json
{
  "detected_domains": [
    {
      "domain": "Devops",
      "confidence": 0.782,
      "keyword_matches": 5
    },
    {
      "domain": "Software Engineering",
      "confidence": 0.456,
      "keyword_matches": 2
    }
  ],
  "primary_domain": "Devops"
}
```

---

### 3. Suggest Domains
**POST** `/api/trustscore/topics/suggest-domains/`

Get domain suggestions based on content.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "I build mobile apps for iOS and Android using React Native"
}
```

**Response:** `200 OK`
```json
{
  "suggestions": [
    "Mobile Development",
    "Software Engineering",
    "Web Development"
  ]
}
```

---

## Mismatch Scoring

### Formula
```
If match found:
  mismatch_percentage = (1 - match_confidence) × 100

If no match:
  mismatch_percentage = 100
```

### Interpretation Thresholds

| Mismatch % | Interpretation |
|------------|----------------|
| 0-20% | Strong match - claimed domain aligns well |
| 20-50% | Moderate match - some alignment |
| 50-80% | Weak match - limited alignment |
| 80-100% | No match - content doesn't align |

---

## Detection Algorithm

### 1. Topic Extraction (LDA)
- Splits text into sentences
- Creates document-term matrix
- Applies Latent Dirichlet Allocation
- Extracts top 5 words per topic

### 2. Domain Detection
**Keyword Matching (40%)**
- Matches against domain keyword database
- Counts keyword occurrences

**BERT Embeddings (60%)**
- Generates text embedding
- Compares with domain embeddings
- Calculates cosine similarity

**Combined Score:**
```
domain_score = (keyword_score × 0.4) + (embedding_score × 0.6)
```

### 3. Domain Comparison
- Fuzzy matching for claimed domain
- Ranks detected domains
- Calculates mismatch percentage

---

## Python Usage

```python
from services.topic_modeling import analyze_topic_domain

text = "Your profile text here..."
claimed = "Software Engineering"

result = analyze_topic_domain(text, claimed)

print(f"Primary Domain: {result['primary_domain']}")
print(f"Mismatch: {result['mismatch_percentage']}%")
print(f"Topics: {result['topics']}")
```

---

## Example Use Cases

### Use Case 1: Profile Verification
```python
# User claims to be a Data Scientist
text = "Expert in machine learning and statistical analysis..."
result = analyze_topic_domain(text, "Data Science")

if result['mismatch_percentage'] < 20:
    print("✓ Profile verified")
else:
    print("⚠ Profile may need review")
```

### Use Case 2: Domain Suggestion
```python
# Help user choose correct domain
text = "I build responsive websites with React and Node.js"
suggestions = get_domain_suggestions(text)
print(f"Suggested domains: {suggestions}")
# Output: ['Web Development', 'Software Engineering']
```

### Use Case 3: Content Analysis
```python
# Analyze job description
text = "Looking for DevOps engineer with Kubernetes experience"
domains = detect_domain_from_text(text)
print(f"Job is for: {domains[0]['domain']}")
# Output: Devops
```

---

## Response Examples

### Strong Match (14% mismatch)
```json
{
  "claimed_domain": "Software Engineering",
  "primary_domain": "Software Engineering",
  "mismatch_percentage": 14.4,
  "interpretation": "Strong match - claimed domain aligns well with content"
}
```

### Weak Match (75% mismatch)
```json
{
  "claimed_domain": "Data Science",
  "primary_domain": "Web Development",
  "mismatch_percentage": 75.2,
  "interpretation": "Weak match - limited alignment with claimed domain"
}
```

### No Match (100% mismatch)
```json
{
  "claimed_domain": "Software Engineering",
  "primary_domain": "Graphic Design",
  "mismatch_percentage": 100.0,
  "interpretation": "No match - content does not align with claimed domain"
}
```

---

## Testing

```bash
cd ai
python test_topic_modeling.py
```

---

## Error Responses

**400 Bad Request**
```json
{
  "error": "Text field is required"
}
```

**401 Unauthorized**
```json
{
  "detail": "Authentication credentials were not provided."
}
```

**500 Internal Server Error**
```json
{
  "error": "Error message details"
}
```

---

## Models Used

- **LDA**: Scikit-learn LatentDirichletAllocation
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Similarity**: Cosine similarity

---

## Performance

- **Topic Extraction**: ~100ms per text
- **Domain Detection**: ~150ms per text
- **Complete Analysis**: ~250ms per text
