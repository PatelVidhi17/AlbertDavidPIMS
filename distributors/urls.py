from django.urls import path
from . import views

urlpatterns = [
    path('', views.distributor_list, name='distributors'),
    path('enquiry/', views.distributor_enquiry, name='distributor_enquiry'),

]