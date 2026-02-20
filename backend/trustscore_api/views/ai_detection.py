from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../../ai'))
from services.ai_detection import detect_ai_text

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def detect_ai_content(request):
    """Detect if text is AI-generated"""
    text = request.data.get('text', '')
    
    if not text:
        return Response({
            'error': 'Text field is required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = detect_ai_text(text)
        return Response(result, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def batch_detect_ai(request):
    """Detect AI content for multiple texts"""
    texts = request.data.get('texts', [])
    
    if not texts or not isinstance(texts, list):
        return Response({
            'error': 'texts field must be a non-empty array'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        results = [detect_ai_text(text) for text in texts]
        return Response({
            'count': len(results),
            'results': results
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
