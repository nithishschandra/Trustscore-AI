from django.contrib import admin
from trustscore_api.models import UserProfile, TrustScore

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'trust_score', 'word_count', 'updated_at']
    list_filter = ['updated_at', 'created_at']
    search_fields = ['user__username', 'profile_text']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(TrustScore)
class TrustScoreAdmin(admin.ModelAdmin):
    list_display = ['user', 'score', 'anomaly_detected', 'created_at']
    list_filter = ['anomaly_detected', 'created_at']
    search_fields = ['user__username', 'text_data']
    readonly_fields = ['created_at']
