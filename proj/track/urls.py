from django.urls import path
from .views import *

urlpatterns = [
    path('', track, name='alltracks'),
    path('gettrackbyid/<int:id>/', gettrackbyid, name='gettrackbyid'),
    path('updatetrack/<int:id>/', updatetrack, name='updatetrack'),
    path('inserttrack/', inserttrack, name='inserttrack'),
    path('deletetrack/<int:id>/', deletetrack ,name='deletetrack'),
]
