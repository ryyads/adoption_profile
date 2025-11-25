from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('adopt/', views.adopt, name='adopt'),
    path('about/', views.about, name='about'),
    path('faq/', views.faq, name='faq'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='user_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/add-favorite/', views.add_favorite, name='add_favorite'),
    path('sign-out/', views.sign_out, name='sign_out'),
]