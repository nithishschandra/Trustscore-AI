# TrustScore API Documentation

## Base URL
```
http://localhost:8000/api
```

## Authentication
All endpoints (except registration and login) require JWT authentication.

Include token in header:
```
Authorization: Bearer <access_token>
```

---

## Endpoints

### 1. User Registration
**POST** `/trustscore/register/`

Register a new user account.

**Request:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:** `201 Created`
```json
{
  "username": "john_doe",
  "email": "john@example.com"
}
```

---

### 2. Login (Get JWT Token)
**POST** `/auth/login/`

Obtain JWT access and refresh tokens.

**Request:**
```json
{
  "username": "john_doe",
  "password": "securepassword123"
}
```

**Response:** `200 OK`
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### 3. Submit Profile Text
**POST** `/trustscore/profile/submit/`

Submit or update user profile text.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "profile_text": "I am a reliable software developer with 5 years of experience. I value honesty and transparency in all my work."
}
```

**Response:** `201 Created` or `200 OK`
```json
{
  "message": "Profile submitted successfully",
  "profile_id": 1
}
```

---

### 4. Calculate Trust Score
**POST** `/trustscore/score/calculate/`

Calculate trust score for the user's profile.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "username": "john_doe",
  "profile_text": "I am a reliable software developer...",
  "trust_score": 0.847,
  "sentiment_score": 0.892,
  "anomaly_score": 1.0,
  "word_count": 18,
  "updated_at": "2024-01-15T10:30:00Z"
}
```

---

### 5. Get Detailed Breakdown
**GET** `/trustscore/score/breakdown/`

Get detailed breakdown of trust score components.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "trust_score": 0.847,
  "breakdown": {
    "overall_score": 0.847,
    "components": {
      "sentiment": {
        "score": 0.892,
        "weight": 0.5,
        "contribution": 0.446,
        "description": "Positive sentiment indicates trustworthy content"
      },
      "anomaly_detection": {
        "score": 1.0,
        "weight": 0.3,
        "contribution": 0.3,
        "description": "Detects unusual patterns in the text",
        "is_anomaly": false
      },
      "length_appropriateness": {
        "score": 0.36,
        "weight": 0.2,
        "contribution": 0.072,
        "description": "Optimal length: 50-500 words",
        "word_count": 18
      }
    },
    "recommendations": [
      "Add more details to improve trust score"
    ]
  },
  "profile_text": "I am a reliable software developer...",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

### 6. Get Current Profile
**GET** `/trustscore/profile/`

Retrieve current user's profile information.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "username": "john_doe",
  "profile_text": "I am a reliable software developer...",
  "trust_score": 0.847,
  "sentiment_score": 0.892,
  "anomaly_score": 1.0,
  "word_count": 18,
  "updated_at": "2024-01-15T10:30:00Z"
}
```

---

## Trust Score Calculation

The trust score is calculated using three components:

1. **Sentiment Score (50%)**: Analyzes positive/negative sentiment using NLP
2. **Anomaly Detection (30%)**: Detects unusual patterns in text
3. **Length Appropriateness (20%)**: Optimal range is 50-500 words

**Formula:**
```
trust_score = (sentiment * 0.5) + (anomaly * 0.3) + (length * 0.2)
```

**Score Range:** 0.0 - 1.0 (higher is better)

---

## Error Responses

**400 Bad Request**
```json
{
  "error": "Trust score not calculated. Please calculate score first."
}
```

**401 Unauthorized**
```json
{
  "detail": "Authentication credentials were not provided."
}
```

**404 Not Found**
```json
{
  "error": "No profile found. Please submit profile text first."
}
```
