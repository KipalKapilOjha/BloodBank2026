from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('availability/', views.availability, name='availability'),
    path('campaigns/', views.campaigns, name='campaigns'),
    path('campaign/<int:pk>/', views.campaign_detail, name='campaign_detail'),
    path('request-blood/', views.request_blood, name='request_blood'),
    path('my-requests/', views.my_requests, name='my_requests'),
    path('become-donor/', views.become_donor, name='become_donor'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
]
