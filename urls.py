from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('adopt/', views.adopt, name='adopt'),
    path('about/', views.about, name='about'),
    path('faq/', views.faq, name='faq'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'), 
    path("profile/", views.user_profile, name="user_profile"),
    path("sign-out/", views.sign_out, name="sign_out"), # Sign In
]