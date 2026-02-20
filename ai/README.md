# TrustScore AI Services

Complete AI/ML module for text analysis, skill extraction, and AI detection.

## 🚀 Features

### 1. NLP Services (`nlp_service.py`)
- Sentiment analysis using HuggingFace Transformers
- Text feature extraction
- Trust score calculation

### 2. Anomaly Detection (`anomaly_service.py`)
- Isolation Forest for anomaly detection
- Pattern recognition in trust scores
- Historical data training

### 3. Skill Extraction (`skill_extraction.py`)
- Technical skill identification (60+ skills)
- Named Entity Recognition (NER)
- Semantic clustering using embeddings
- Confidence scoring
- Category classification

### 4. AI Detection (`ai_detection.py`)
- Perplexity scoring with GPT-2
- Repetition pattern analysis
- Entropy calculation
- Burstiness measurement
- AI probability estimation

### 5. Topic Modeling (`topic_modeling.py`)
- LDA-based topic extraction
- BERT embeddings for domain detection
- Domain comparison and mismatch calculation
- 10+ professional domain support

---

## 📦 Installation

```bash
cd ai
pip install -r requirements.txt
```

**Dependencies:**
- transformers==4.36.0
- torch==2.1.0
- scikit-learn==1.3.2
- numpy==1.26.2
- pandas==2.1.4
- sentence-transformers==2.2.2

---

## 🎯 Quick Start

### Sentiment Analysis
```python
from services.nlp_service import analyze_sentiment

text = "I am a reliable and trustworthy professional"
score = analyze_sentiment(text)
print(f"Sentiment: {score}")  # 0.0-1.0
```

### Skill Extraction
```python
from services.skill_extraction import analyze_skills

text = "Expert Python developer with Django and React experience"
result = analyze_skills(text)
print(f"Found {result['total_skills']} skills")
for skill in result['skills']:
    print(f"- {skill['skill']}: {skill['confidence']}")
```

### AI Detection
```python
from services.ai_detection import detect_ai_text

text = "Your text here..."
result = detect_ai_text(text)
print(f"AI Probability: {result['ai_probability']:.1%}")
print(f"Classification: {result['classification']}")
```

### Topic Modeling
```python
from services.topic_modeling import analyze_topic_domain

text = "Software engineer with Python and Java experience"
result = analyze_topic_domain(text, claimed_domain="Software Engineering")
print(f"Primary Domain: {result['primary_domain']}")
print(f"Mismatch: {result['mismatch_percentage']}%")
```

---

## 🧪 Testing

```bash
# Test sentiment analysis
python -c "from services.nlp_service import analyze_sentiment; print(analyze_sentiment('Great work!'))"

# Test skill extraction
python test_skill_extraction.py

# Test AI detection
python test_ai_detection.py

# Test topic modeling
python test_topic_modeling.py

# Run examples
python example_skill_extraction.py
python example_ai_detection.py
python example_topic_modeling.py
```

---

## 📊 API Integration

All services are integrated with Django REST API:

- **POST** `/api/trustscore/skills/extract/` - Extract skills
- **POST** `/api/trustscore/skills/verify/` - Verify skill
- **POST** `/api/trustscore/ai-detection/detect/` - Detect AI text
- **POST** `/api/trustscore/ai-detection/batch/` - Batch detection
- **POST** `/api/trustscore/topics/analyze/` - Analyze topics & domains
- **POST** `/api/trustscore/topics/detect-domain/` - Detect domain

See `SKILL_EXTRACTION_DOCS.md`, `AI_DETECTION_DOCS.md`, and `TOPIC_MODELING_DOCS.md` for details.

---

## 🏗️ Architecture

```
ai/
├── services/
│   ├── nlp_service.py          # Sentiment & NLP
│   ├── anomaly_service.py      # Anomaly detection
│   ├── skill_extraction.py     # Skill extraction
│   ├── ai_detection.py         # AI text detection
│   └── topic_modeling.py       # Topic & domain analysis
├── models/                     # Saved models
├── utils/                      # Utilities
├── test_skill_extraction.py
├── test_ai_detection.py
├── test_topic_modeling.py
├── example_skill_extraction.py
├── example_ai_detection.py
├── example_topic_modeling.py
└── requirements.txt
```

---

## 🎓 Models Used

1. **distilbert-base-uncased-finetuned-sst-2-english** - Sentiment analysis
2. **dslim/bert-base-NER** - Named Entity Recognition
3. **sentence-transformers/all-MiniLM-L6-v2** - Embeddings
4. **gpt2** - Perplexity calculation

---

## 📈 Performance

- **Sentiment Analysis**: ~50ms per text
- **Skill Extraction**: ~200ms per text
- **AI Detection**: ~300ms per text
- **Topic Modeling**: ~250ms per text
- **Batch Processing**: Supported for all services

---

## 🔧 Configuration

Models are loaded on first import. To optimize:

```python
# Preload models at startup
from services import nlp_service, skill_extraction, ai_detection
```

---

## 📝 Examples

See example files:
- `example_skill_extraction.py` - Skill extraction demo
- `example_ai_detection.py` - AI detection demo
- `example_topic_modeling.py` - Topic modeling demo

---

## 🐛 Troubleshooting

### Import Errors
```bash
# Ensure correct Python path
export PYTHONPATH="${PYTHONPATH}:/path/to/ai"
```

### Model Download Issues
```bash
# Models download automatically on first use
# Ensure internet connection
```

### Memory Issues
```bash
# Use CPU instead of GPU
export CUDA_VISIBLE_DEVICES=""
```

---

## 📚 Documentation

- `SKILL_EXTRACTION_DOCS.md` - Skill extraction API
- `AI_DETECTION_DOCS.md` - AI detection API
- `TOPIC_MODELING_DOCS.md` - Topic modeling API
- `../backend/API_DOCS.md` - Complete API docs

---

## 🤝 Contributing

1. Add new services to `services/` directory
2. Update `services/__init__.py`
3. Create test files
4. Update documentation

---

## 📄 License

Part of TrustScore project
