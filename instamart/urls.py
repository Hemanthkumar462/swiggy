from django.urls import path
from instamart.views import *

urlpatterns = [
    path('store/', store, name='store'),
]