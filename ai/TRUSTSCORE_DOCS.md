# TrustScore Weighted Scoring System

## Overview

Comprehensive scoring system that evaluates profile trustworthiness using 5 weighted components with AI-powered analysis.

## Scoring Components

### 1. Profile Authenticity (30%)
Evaluates profile completeness and domain alignment.

**Factors:**
- **Length Score (30%)**: Optimal word count (50-500 words)
- **Sentiment Score (30%)**: Positive sentiment indicates authenticity
- **Domain Score (40%)**: Alignment with claimed domain

**Calculation:**
```
authenticity = (length × 0.3) + (sentiment × 0.3) + (domain_alignment × 0.4)
```

---

### 2. Skill Consistency (25%)
Measures skill detection and claimed vs detected match.

**Factors:**
- **Detection Score (40%)**: Number of skills detected
- **Average Confidence (30%)**: Confidence of detected skills
- **Match Score (30%)**: Claimed skills found in text

**Calculation:**
```
consistency = (detection × 0.4) + (avg_confidence × 0.3) + (match × 0.3)
```

---

### 3. Content Quality (20%)
Assesses writing quality and structure.

**Factors:**
- **Structure Score (40%)**: Sentence structure (4-8 sentences per 100 words)
- **Length Quality (30%)**: Average sentence length (15-25 words)
- **Diversity (30%)**: Vocabulary diversity (unique/total words)

**Calculation:**
```
quality = (structure × 0.4) + (length_quality × 0.3) + (diversity × 0.3)
```

---

### 4. AI Probability Risk (15%)
Detects AI-generated content (inverted score).

**Factors:**
- AI probability from perplexity, repetition, entropy analysis
- Lower AI probability = Higher score

**Calculation:**
```
risk_score = 1 - ai_probability
```

---

### 5. Behavioral Patterns (10%)
Analyzes engagement and writing patterns.

**Factors:**
- **Engagement Score (40%)**: First-person usage (5-15% optimal)
- **Action Score (30%)**: Action verbs indicating active voice
- **Specificity Score (30%)**: Numbers and specific terms

**Calculation:**
```
behavioral = (engagement × 0.4) + (action × 0.3) + (specificity × 0.3)
```

---

## Final Score Calculation

```
final_score = (authenticity × 0.30) + 
              (skill_consistency × 0.25) + 
              (content_quality × 0.20) + 
              (ai_risk × 0.15) + 
              (behavioral × 0.10)
```

**Range:** 0.0 - 1.0

---

## Grading Scale

| Score Range | Grade | Risk Level |
|-------------|-------|------------|
| 0.90 - 1.00 | A+ | Low |
| 0.85 - 0.89 | A | Low |
| 0.80 - 0.84 | A- | Low |
| 0.75 - 0.79 | B+ | Medium |
| 0.70 - 0.74 | B | Medium |
| 0.65 - 0.69 | B- | Medium |
| 0.60 - 0.64 | C+ | Medium |
| 0.55 - 0.59 | C | Medium |
| 0.50 - 0.54 | C- | Medium |
| 0.40 - 0.49 | D | High |
| 0.00 - 0.39 | F | High |

---

## API Endpoints

### 1. Calculate Comprehensive Score
**POST** `/api/trustscore/score/comprehensive/`

Calculate TrustScore with all components for any text.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "I am a senior software engineer with 8 years of experience...",
  "claimed_domain": "Software Engineering",
  "claimed_skills": ["Python", "JavaScript", "React", "Django"]
}
```

**Response:** `200 OK`
```json
{
  "final_score": 0.847,
  "grade": "A",
  "risk_level": "Low",
  "components": {
    "profile_authenticity": {
      "score": 0.892,
      "weight": 0.30,
      "contribution": 0.268,
      "details": {
        "length_score": 0.950,
        "sentiment_score": 0.885,
        "domain_score": 0.856,
        "word_count": 125
      }
    },
    "skill_consistency": {
      "score": 0.823,
      "weight": 0.25,
      "contribution": 0.206,
      "details": {
        "detection_score": 0.700,
        "avg_confidence": 0.950,
        "match_score": 1.000,
        "total_skills": 8
      }
    },
    "content_quality": {
      "score": 0.856,
      "weight": 0.20,
      "contribution": 0.171,
      "details": {
        "structure_score": 0.900,
        "length_quality": 0.850,
        "diversity": 0.820,
        "sentence_count": 6
      }
    },
    "ai_risk": {
      "score": 0.782,
      "weight": 0.15,
      "contribution": 0.117,
      "details": {
        "ai_probability": 0.218,
        "classification": "Human-written",
        "confidence": "high"
      }
    },
    "behavioral_patterns": {
      "score": 0.845,
      "weight": 0.10,
      "contribution": 0.085,
      "details": {
        "engagement_score": 0.900,
        "action_score": 0.850,
        "specificity_score": 0.800,
        "first_person_ratio": 0.096
      }
    }
  },
  "recommendations": [
    "Excellent profile! Maintain current quality."
  ]
}
```

---

### 2. Calculate Profile Score
**POST** `/api/trustscore/score/profile/`

Calculate TrustScore for user's saved profile.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "claimed_domain": "Data Science",
  "claimed_skills": ["Python", "TensorFlow", "Machine Learning"]
}
```

**Response:** `200 OK`
```json
{
  "final_score": 0.823,
  "grade": "A-",
  "risk_level": "Low",
  "components": {...},
  "recommendations": [...]
}
```

---

## Python Usage

```python
from services.trustscore_calculator import calculate_trustscore

text = """
I am a senior software engineer with 8 years of experience building 
scalable applications. Expert in Python, JavaScript, and cloud architecture.
"""

result = calculate_trustscore(
    text=text,
    claimed_domain='Software Engineering',
    claimed_skills=['Python', 'JavaScript', 'AWS']
)

print(f"Final Score: {result['final_score']:.3f}")
print(f"Grade: {result['grade']}")
print(f"Risk Level: {result['risk_level']}")

# Component breakdown
for comp_name, comp_data in result['components'].items():
    print(f"{comp_name}: {comp_data['score']:.3f} (weight: {comp_data['weight']})")

# Recommendations
for rec in result['recommendations']:
    print(f"• {rec}")
```

---

## Interpretation Guide

### Excellent Score (0.85+)
- Strong profile authenticity
- Consistent skill claims
- High-quality content
- Low AI probability
- Good behavioral patterns
- **Action:** Approve with confidence

### Good Score (0.70-0.84)
- Solid overall profile
- Minor improvements needed
- **Action:** Approve with standard review

### Fair Score (0.55-0.69)
- Some concerns present
- Multiple areas need improvement
- **Action:** Request profile enhancement

### Poor Score (< 0.55)
- Significant issues detected
- High risk indicators
- **Action:** Reject or request major revision

---

## Recommendations System

Automatic recommendations based on component scores:

| Component Score | Recommendation |
|----------------|----------------|
| Authenticity < 0.7 | Improve profile completeness and domain alignment |
| Skill Consistency < 0.7 | Add more specific technical skills and examples |
| Content Quality < 0.7 | Enhance writing quality and structure |
| AI Risk < 0.7 | Content appears AI-generated, add personal touch |
| Behavioral < 0.7 | Use more active voice and specific examples |

---

## Example Scenarios

### Scenario 1: Excellent Profile
```
Text: Detailed, authentic profile with specific examples
Final Score: 0.892 | Grade: A+ | Risk: Low
Recommendation: Excellent profile! Maintain current quality.
```

### Scenario 2: AI-Generated Content
```
Text: Generic, formal text with high AI probability
Final Score: 0.423 | Grade: D | Risk: High
Recommendation: Content appears AI-generated, add personal touch
```

### Scenario 3: Domain Mismatch
```
Text: Graphic design profile claiming software engineering
Final Score: 0.512 | Grade: C- | Risk: Medium
Recommendation: Improve profile completeness and domain alignment
```

---

## Testing

```bash
cd ai
python test_trustscore.py
```

---

## Component Weight Rationale

1. **Profile Authenticity (30%)** - Most critical for trust
2. **Skill Consistency (25%)** - Key for professional credibility
3. **Content Quality (20%)** - Important for overall impression
4. **AI Risk (15%)** - Growing concern in digital profiles
5. **Behavioral Patterns (10%)** - Supporting indicator

---

## Error Responses

**400 Bad Request**
```json
{
  "error": "Text field is required"
}
```

**404 Not Found**
```json
{
  "error": "No profile found. Please submit profile text first."
}
```

**500 Internal Server Error**
```json
{
  "error": "Error message details"
}
```

---

## Performance

- **Calculation Time**: ~500-800ms per profile
- **Components**: All 5 calculated in parallel
- **Caching**: Results can be cached for 24 hours

---

## Best Practices

1. **Minimum Text Length**: 50 words for reliable scoring
2. **Claimed Skills**: Provide 3-10 skills for best results
3. **Domain**: Always specify claimed domain
4. **Updates**: Recalculate after profile changes
