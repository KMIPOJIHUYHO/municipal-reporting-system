from django.urls import path
from . import views

urlpatterns = [
    path('track/<str:ref>/', views.track_issue, name='track_issue'),
]