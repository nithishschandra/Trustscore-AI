from django.db import models
from django.contrib.auth.models import User

class TrustScore(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.FloatField()
    text_data = models.TextField()
    anomaly_detected = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        app_label = 'api'
        ordering = ['-created_at']
