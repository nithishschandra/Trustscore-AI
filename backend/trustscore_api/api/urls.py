from django.urls import path, include
from rest_framework.routers import DefaultRouter
from trustscore_api.views import (
    TrustScoreViewSet, UserRegistrationView, submit_profile, 
    calculate_score, get_breakdown, get_profile
)

router = DefaultRouter()
router.register(r'history', TrustScoreViewSet, basename='trustscore')

urlpatterns = [
    path('', include(router.urls)),
    path('analyze/', TrustScoreViewSet.as_view({'post': 'analyze'}), name='analyze'),
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('profile/submit/', submit_profile, name='submit_profile'),
    path('profile/', get_profile, name='get_profile'),
    path('score/calculate/', calculate_score, name='calculate_score'),
    path('score/breakdown/', get_breakdown, name='score_breakdown'),
]
