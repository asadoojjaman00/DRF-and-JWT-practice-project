from django.urls import path
from .views import register, login,dashboard
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('register/', register, name = 'name'),
    path('login/', login, name ='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('api/token/', TokenObtainPairView.as_view(),name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(),name='token_refresh'),
]
