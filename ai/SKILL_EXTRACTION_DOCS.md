# Skill Extraction API Documentation

## Overview

The Skill Extraction service uses HuggingFace Transformers to extract technical skills from text, identify claimed skills, perform keyword clustering, and return confidence scores.

## Features

- ✅ **Keyword Matching**: Matches against 60+ technical skills database
- ✅ **NER (Named Entity Recognition)**: Extracts entities using BERT-based NER
- ✅ **Semantic Clustering**: Groups similar skills using sentence embeddings
- ✅ **Confidence Scoring**: Provides confidence scores for each skill
- ✅ **Category Classification**: Organizes skills by category (languages, frameworks, databases, cloud, ML/AI, tools)

---

## API Endpoints

### 1. Extract Skills
**POST** `/api/trustscore/skills/extract/`

Extract all technical skills from provided text.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "I am a senior software engineer with 5 years of experience in Python and JavaScript. Expert in React, Django, and PostgreSQL. Proficient with AWS, Docker, and Kubernetes."
}
```

**Response:** `200 OK`
```json
{
  "total_skills": 8,
  "skills": [
    {
      "skill": "python",
      "category": "languages",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "javascript",
      "category": "languages",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "react",
      "category": "frameworks",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "django",
      "category": "frameworks",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "postgresql",
      "category": "databases",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "aws",
      "category": "cloud",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "docker",
      "category": "cloud",
      "confidence": 0.95,
      "method": "keyword_match"
    },
    {
      "skill": "kubernetes",
      "category": "cloud",
      "confidence": 0.95,
      "method": "keyword_match"
    }
  ],
  "clusters": {
    "cluster_0": [
      {"skill": "python", "category": "languages", "confidence": 0.95, "method": "keyword_match"},
      {"skill": "javascript", "category": "languages", "confidence": 0.95, "method": "keyword_match"}
    ],
    "cluster_1": [
      {"skill": "react", "category": "frameworks", "confidence": 0.95, "method": "keyword_match"},
      {"skill": "django", "category": "frameworks", "confidence": 0.95, "method": "keyword_match"}
    ],
    "cluster_2": [
      {"skill": "postgresql", "category": "databases", "confidence": 0.95, "method": "keyword_match"},
      {"skill": "aws", "category": "cloud", "confidence": 0.95, "method": "keyword_match"},
      {"skill": "docker", "category": "cloud", "confidence": 0.95, "method": "keyword_match"},
      {"skill": "kubernetes", "category": "cloud", "confidence": 0.95, "method": "keyword_match"}
    ]
  },
  "categories": {
    "languages": 2,
    "frameworks": 2,
    "databases": 1,
    "cloud": 3
  },
  "top_skills": [
    {"skill": "python", "category": "languages", "confidence": 0.95, "method": "keyword_match"},
    {"skill": "javascript", "category": "languages", "confidence": 0.95, "method": "keyword_match"},
    {"skill": "react", "category": "frameworks", "confidence": 0.95, "method": "keyword_match"}
  ]
}
```

---

### 2. Verify Skill
**POST** `/api/trustscore/skills/verify/`

Verify if a specific skill is mentioned in text with confidence score.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "I have 5 years of experience in Python and expert in Django.",
  "skill": "Python"
}
```

**Response:** `200 OK`
```json
{
  "skill": "Python",
  "confidence": 0.95,
  "verified": true
}
```

---

## Skill Categories

The system recognizes skills in the following categories:

### Languages
`python`, `java`, `javascript`, `typescript`, `c++`, `c#`, `ruby`, `go`, `rust`, `php`, `swift`, `kotlin`, `scala`

### Frameworks
`react`, `angular`, `vue`, `django`, `flask`, `spring`, `express`, `fastapi`, `rails`, `laravel`, `nextjs`, `nodejs`

### Databases
`postgresql`, `mysql`, `mongodb`, `redis`, `elasticsearch`, `cassandra`, `dynamodb`, `oracle`, `sql`

### Cloud & DevOps
`aws`, `azure`, `gcp`, `docker`, `kubernetes`, `terraform`, `jenkins`, `gitlab`, `github`

### ML/AI
`tensorflow`, `pytorch`, `scikit-learn`, `keras`, `pandas`, `numpy`, `opencv`, `nlp`, `machine learning`, `deep learning`

### Tools
`git`, `jira`, `confluence`, `postman`, `vscode`, `intellij`, `eclipse`

---

## Confidence Scoring

Confidence scores are calculated based on:

1. **Keyword Match (0.95)**: Direct mention of skill in text
2. **Experience Indicators (0.95)**: Mentions like "5 years of Python", "expert in Django"
3. **Proficiency Indicators (0.85)**: Terms like "proficient", "skilled", "familiar"
4. **NER Detection (0.7-1.0)**: Entity recognition confidence from BERT model

---

## Clustering Algorithm

Skills are clustered using:
- **Embeddings**: Sentence-BERT (all-MiniLM-L6-v2)
- **Algorithm**: K-Means clustering
- **Purpose**: Group semantically similar skills together

---

## Python Usage Example

```python
from services.skill_extraction import analyze_skills, get_skill_confidence

# Extract all skills
text = "Expert Python developer with Django and React experience"
result = analyze_skills(text)

print(f"Found {result['total_skills']} skills")
for skill in result['skills']:
    print(f"{skill['skill']}: {skill['confidence']}")

# Verify specific skill
confidence = get_skill_confidence(text, "Python")
print(f"Python confidence: {confidence}")
```

---

## Testing

Run the test script:
```bash
cd ai
python test_skill_extraction.py
```

---

## Models Used

1. **NER**: `dslim/bert-base-NER` - Named Entity Recognition
2. **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` - Semantic similarity
3. **Clustering**: Scikit-learn K-Means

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
