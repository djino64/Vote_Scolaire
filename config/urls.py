from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('admin/', admin.site.urls),

    # 🔐 LOGIN JWT
    path('api/login/', TokenObtainPairView.as_view()),

    # 📦 APPS
    path('api/', include('apps.elections.urls')),
    path('api/', include('apps.votes.urls')),
]