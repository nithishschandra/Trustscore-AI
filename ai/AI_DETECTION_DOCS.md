# AI-Generated Text Detection API

## Overview

Detects probability of AI-generated text using advanced NLP techniques:
- **Perplexity Scoring**: Measures text predictability using GPT-2
- **Repetition Patterns**: Analyzes n-gram and consecutive word repetition
- **Entropy Calculation**: Measures information density at word and character levels
- **Burstiness Analysis**: Evaluates sentence length variance

## Detection Algorithm

### Metrics

#### 1. Perplexity (40% weight)
- Uses GPT-2 language model
- Lower perplexity → More AI-like
- Typical ranges:
  - Human text: 50-500
  - AI text: 20-100

#### 2. Repetition Patterns (25% weight)
- Bigram repetition
- Trigram repetition
- Consecutive word repetition
- Higher repetition → More AI-like

#### 3. Entropy (20% weight)
- Word-level entropy
- Character-level entropy
- Lower entropy → More AI-like

#### 4. Burstiness (15% weight)
- Sentence length variance
- Coefficient of variation
- Lower burstiness → More AI-like

### Scoring Formula

```
ai_probability = (perplexity_score × 0.40) + 
                 (repetition × 0.25) + 
                 (entropy_score × 0.20) + 
                 (burstiness_score × 0.15)
```

### Classification Thresholds

- **0.7 - 1.0**: AI-generated (High confidence)
- **0.5 - 0.7**: Likely AI-generated (Medium confidence)
- **0.3 - 0.5**: Possibly human-written (Medium confidence)
- **0.0 - 0.3**: Human-written (High confidence)

---

## API Endpoints

### 1. Detect AI Content
**POST** `/api/trustscore/ai-detection/detect/`

Analyze single text for AI generation probability.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "text": "The implementation of artificial intelligence in modern business operations has become increasingly important. Organizations are leveraging AI technologies to enhance efficiency and productivity."
}
```

**Response:** `200 OK`
```json
{
  "ai_probability": 0.782,
  "classification": "AI-generated",
  "confidence": "high",
  "metrics": {
    "perplexity": 45.23,
    "perplexity_score": 0.874,
    "repetition_score": 0.156,
    "entropy": 0.623,
    "entropy_score": 0.377,
    "burstiness": 0.234,
    "burstiness_score": 0.766
  }
}
```

---

### 2. Batch Detection
**POST** `/api/trustscore/ai-detection/batch/`

Analyze multiple texts at once.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "texts": [
    "Hey! So I was thinking about this project...",
    "The implementation of artificial intelligence...",
    "I've been researching AI detection methods..."
  ]
}
```

**Response:** `200 OK`
```json
{
  "count": 3,
  "results": [
    {
      "ai_probability": 0.234,
      "classification": "Human-written",
      "confidence": "high",
      "metrics": {...}
    },
    {
      "ai_probability": 0.782,
      "classification": "AI-generated",
      "confidence": "high",
      "metrics": {...}
    },
    {
      "ai_probability": 0.456,
      "classification": "Possibly human-written",
      "confidence": "medium",
      "metrics": {...}
    }
  ]
}
```

---

## Python Usage

```python
from services.ai_detection import detect_ai_text

# Analyze text
text = "Your text here..."
result = detect_ai_text(text)

print(f"AI Probability: {result['ai_probability']:.1%}")
print(f"Classification: {result['classification']}")
print(f"Confidence: {result['confidence']}")

# Access detailed metrics
metrics = result['metrics']
print(f"Perplexity: {metrics['perplexity']}")
print(f"Repetition: {metrics['repetition_score']}")
print(f"Entropy: {metrics['entropy']}")
```

---

## Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `ai_probability` | float | Probability score (0-1) |
| `classification` | string | Text classification label |
| `confidence` | string | Confidence level (low/medium/high) |
| `metrics.perplexity` | float | Raw perplexity value |
| `metrics.perplexity_score` | float | Normalized perplexity score (0-1) |
| `metrics.repetition_score` | float | Repetition pattern score (0-1) |
| `metrics.entropy` | float | Text entropy (0-1) |
| `metrics.entropy_score` | float | Normalized entropy score (0-1) |
| `metrics.burstiness` | float | Sentence variance (0-1) |
| `metrics.burstiness_score` | float | Normalized burstiness score (0-1) |

---

## Interpretation Guide

### High AI Probability (0.7+)
- Low perplexity (< 50)
- High repetition patterns
- Low entropy
- Low burstiness
- **Action**: Flag for review

### Medium AI Probability (0.3-0.7)
- Moderate metrics
- Mixed signals
- **Action**: Manual review recommended

### Low AI Probability (< 0.3)
- High perplexity (> 100)
- Low repetition
- High entropy
- High burstiness
- **Action**: Likely authentic

---

## Limitations

1. **Minimum Text Length**: Requires at least 20 characters for reliable analysis
2. **Language**: Optimized for English text
3. **Context**: May misclassify highly technical or formal writing
4. **Evolving AI**: Detection accuracy may vary with newer AI models

---

## Testing

```bash
cd ai
python test_ai_detection.py
```

---

## Example Results

### Human Text
```
Text: "Hey! So I was thinking about this project..."
AI Probability: 23.4%
Classification: Human-written
Confidence: HIGH
```

### AI Text
```
Text: "The implementation of artificial intelligence..."
AI Probability: 78.2%
Classification: AI-generated
Confidence: HIGH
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

## Model Information

- **Perplexity Model**: GPT-2 (OpenAI)
- **Framework**: HuggingFace Transformers
- **Analysis**: Statistical + ML-based approach
