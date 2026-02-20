from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('trustscore_api.authentication.urls')),
    path('api/trustscore/', include('trustscore_api.api.urls')),
]
