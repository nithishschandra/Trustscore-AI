from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../../ai'))
from services.skill_extraction import analyze_skills, get_skill_confidence

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def extract_skills_endpoint(request):
    """Extract technical skills from provided text"""
    text = request.data.get('text', '')
    
    if not text:
        return Response({
            'error': 'Text field is required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = analyze_skills(text)
        return Response(result, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_skill(request):
    """Verify if a specific skill is mentioned in text with confidence score"""
    text = request.data.get('text', '')
    skill = request.data.get('skill', '')
    
    if not text or not skill:
        return Response({
            'error': 'Both text and skill fields are required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        confidence = get_skill_confidence(text, skill)
        return Response({
            'skill': skill,
            'confidence': confidence,
            'verified': confidence > 0.5
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
