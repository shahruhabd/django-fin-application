from django.urls import path
from .views import BanksView

urlpatterns = [
    path('banks/', BanksView.as_view(), name='banks-list'),
]