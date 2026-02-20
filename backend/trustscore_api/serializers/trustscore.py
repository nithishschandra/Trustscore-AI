from rest_framework import serializers
from trustscore_api.models import TrustScore

class TrustScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrustScore
        fields = ['id', 'score', 'text_data', 'anomaly_detected', 'created_at']
        read_only_fields = ['id', 'created_at']
