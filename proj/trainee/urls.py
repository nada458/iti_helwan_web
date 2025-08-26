from django.urls import path
from .views import *

urlpatterns = [
    path('', trainee, name='alltrainee'),
    path('gettraineebyid/<int:id>/', gettraineebyid, name='gettraineebyid'),
    path('updatetrainee/<int:id>/', updatetrainee, name='updatetrainee'),
    path('inserttrainee/', inserttrainee, name='inserttrainee'),
    path('deletetrainee/<int:id>/', deletetrainee ,name='deletetrainee'),

] 
