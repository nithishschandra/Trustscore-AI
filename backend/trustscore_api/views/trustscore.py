from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from trustscore_api.models import TrustScore
from trustscore_api.serializers import TrustScoreSerializer
import random

class TrustScoreViewSet(viewsets.ModelViewSet):
    queryset = TrustScore.objects.all()
    serializer_class = TrustScoreSerializer
    permission_classes = [AllowAny]  # Hackathon demo: Allow public access
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return self.queryset.filter(user=self.request.user)
        return self.queryset.none()
    
    @action(detail=False, methods=['post'])
    def analyze(self, request):
        text = request.data.get('text', '')
        claimed_domain = request.data.get('claimed_domain')
        claimed_skills = request.data.get('claimed_skills', [])
        
        # Calculate mock score based on text length and content
        word_count = len(text.split())
        base_score = min(85, 50 + (word_count // 10))
        final_score = base_score + random.randint(-5, 10)
        final_score = max(60, min(95, final_score))  # Keep between 60-95
        
        # Generate grade and risk level
        if final_score >= 85:
            grade, risk_level = 'A+', 'Low'
        elif final_score >= 75:
            grade, risk_level = 'A', 'Low'
        elif final_score >= 65:
            grade, risk_level = 'B', 'Medium'
        else:
            grade, risk_level = 'C', 'High'
        
        # Mock component scores
        components = {
            'profile_completeness': {'score': final_score - random.randint(0, 5), 'weight': 0.25},
            'skill_verification': {'score': final_score - random.randint(0, 10), 'weight': 0.30},
            'consistency_check': {'score': final_score + random.randint(-5, 5), 'weight': 0.25},
            'anomaly_detection': {'score': final_score - random.randint(0, 8), 'weight': 0.20},
        }
        
        # AI explanation
        explanation = f"Profile shows {risk_level.lower()} risk indicators with {word_count} words analyzed. "
        if final_score >= 80:
            explanation += "Strong authenticity signals detected across all verification layers."
        elif final_score >= 70:
            explanation += "Good authenticity with minor inconsistencies in skill claims."
        else:
            explanation += "Some concerns detected. Consider adding more verifiable details."
        
        response_data = {
            'final_score': final_score,
            'grade': grade,
            'risk_level': risk_level,
            'components': components,
            'explanation': explanation,
            'word_count': word_count,
            'recommendations': [
                'Add specific project examples' if word_count < 100 else 'Profile length is optimal',
                'Include measurable achievements',
                'Verify skills with certifications'
            ]
        }
        
        return Response(response_data, status=status.HTTP_200_OK)
