from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../../ai'))
from services.topic_modeling import analyze_topic_domain, detect_domain_from_text, get_domain_suggestions

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def analyze_topics(request):
    """Analyze topics and detect domains from text"""
    text = request.data.get('text', '')
    claimed_domain = request.data.get('claimed_domain', None)
    
    if not text:
        return Response({
            'error': 'Text field is required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = analyze_topic_domain(text, claimed_domain)
        return Response(result, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def detect_domain(request):
    """Detect domain from text without topic analysis"""
    text = request.data.get('text', '')
    
    if not text:
        return Response({
            'error': 'Text field is required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        domains = detect_domain_from_text(text)
        return Response({
            'detected_domains': domains,
            'primary_domain': domains[0]['domain'] if domains else 'Unknown'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def suggest_domains(request):
    """Get domain suggestions based on text content"""
    text = request.data.get('text', '')
    
    if not text:
        return Response({
            'error': 'Text field is required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        suggestions = get_domain_suggestions(text)
        return Response({
            'suggestions': suggestions
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
