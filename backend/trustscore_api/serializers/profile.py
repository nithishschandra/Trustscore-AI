from rest_framework import serializers
from django.contrib.auth.models import User
from trustscore_api.models import UserProfile

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class ProfileSubmissionSerializer(serializers.Serializer):
    profile_text = serializers.CharField()

class TrustScoreDetailSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['username', 'profile_text', 'trust_score', 'sentiment_score', 
                  'anomaly_score', 'word_count', 'updated_at']

class TrustScoreBreakdownSerializer(serializers.Serializer):
    trust_score = serializers.FloatField()
    breakdown = serializers.DictField()
    profile_text = serializers.CharField()
    timestamp = serializers.DateTimeField()
