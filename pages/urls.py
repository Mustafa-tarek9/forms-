
from django.urls import path
from . import views

urlpatterns = [
    path('contact/manual/', views.contact_manual, name='contact_manual'),
    path('contact/form/', views.contact_form, name='contact_form'),
    path('feedback/form/', views.feedback_form, name='feedback_form'),
]
