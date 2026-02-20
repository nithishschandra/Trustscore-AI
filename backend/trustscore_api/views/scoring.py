from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from trustscore_api.models import UserProfile
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../../ai'))
from services.trustscore_calculator import calculate_trustscore

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def calculate_comprehensive_score(request):
    """Calculate comprehensive TrustScore with all components"""
    text = request.data.get('text', '')
    claimed_domain = request.data.get('claimed_domain', None)
    claimed_skills = request.data.get('claimed_skills', [])
    
    if not text:
        return Response({
            'error': 'Text field is required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = calculate_trustscore(text, claimed_domain, claimed_skills)
        
        # Save to user profile if exists
        try:
            profile = UserProfile.objects.get(user=request.user)
            profile.trust_score = result.get('final_score', 0)
            profile.save()
        except UserProfile.DoesNotExist:
            pass
        
        return Response(result, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def calculate_profile_score(request):
    """Calculate TrustScore for user's saved profile"""
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        return Response({
            'error': 'No profile found. Please submit profile text first.'
        }, status=status.HTTP_404_NOT_FOUND)
    
    claimed_domain = request.data.get('claimed_domain', None)
    claimed_skills = request.data.get('claimed_skills', [])
    
    try:
        result = calculate_trustscore(
            profile.profile_text,
            claimed_domain,
            claimed_skills
        )
        
        # Update profile with new score
        profile.trust_score = result.get('final_score', 0)
        profile.save()
        
        return Response(result, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
