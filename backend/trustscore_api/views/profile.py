from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from trustscore_api.models import UserProfile
from trustscore_api.serializers import (
    UserRegistrationSerializer, ProfileSubmissionSerializer,
    TrustScoreDetailSerializer, TrustScoreBreakdownSerializer
)

class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_profile(request):
    serializer = ProfileSubmissionSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    profile_text = serializer.validated_data['profile_text']
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    profile.profile_text = profile_text
    profile.save()
    
    return Response({
        'message': 'Profile submitted successfully',
        'profile_id': profile.id
    }, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def calculate_score(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        return Response({
            'error': 'No profile found. Please submit profile text first.'
        }, status=status.HTTP_404_NOT_FOUND)
    
    # Stub scoring
    profile.trust_score = 0.75
    profile.sentiment_score = 0.75
    profile.anomaly_score = 1.0
    profile.word_count = len(profile.profile_text.split())
    profile.save()
    
    serializer = TrustScoreDetailSerializer(profile)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_breakdown(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        return Response({
            'error': 'No profile found. Please submit profile text first.'
        }, status=status.HTTP_404_NOT_FOUND)
    
    if not profile.trust_score:
        return Response({
            'error': 'Trust score not calculated. Please calculate score first.'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # Stub breakdown
    response_data = {
        'trust_score': profile.trust_score,
        'breakdown': {'message': 'AI features not available'},
        'profile_text': profile.profile_text,
        'timestamp': profile.updated_at
    }
    
    serializer = TrustScoreBreakdownSerializer(response_data)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_profile(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        serializer = TrustScoreDetailSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except UserProfile.DoesNotExist:
        return Response({
            'error': 'No profile found'
        }, status=status.HTTP_404_NOT_FOUND)
