from django.urls import path
from food.views import *

urlpatterns = [
    path('home/', home, name='home'),
]
