from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserProfile, Favorite, AdoptionApplication, Pet
from .forms import UserProfileForm, AddFavoriteForm

def home(request):
    pets = Pet.objects.all()
    return render(request, 'adoption/home.html', {'pets': pets})

def adopt(request):
    return render(request, 'adoption/adopt.html')

def about(request):
    return render(request, 'adoption/about.html')

def faq(request):
    return render(request, 'adoption/faq.html')

def contact(request):
    return render(request, 'adoption/contact.html')

def login_view(request):
    return render(request, 'adoption/login.html')

def sign_out(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect("home")

@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    favorites = Favorite.objects.filter(user=request.user).select_related('pet')
    preferences = profile.preferences.split(',') if profile.preferences else [] 
    history_stats = {
        'approved': AdoptionApplication.objects.filter(user=request.user, status='approved').count(),
        'pending': AdoptionApplication.objects.filter(user=request.user, status='pending').count(),
        'rejected': AdoptionApplication.objects.filter(user=request.user, status='rejected').count(),
    }
    context = {
        'user_name': request.user.get_full_name() or request.user.username,
        'tagline': profile.tagline,
        'email': request.user.email,
        'phone': profile.phone,
        'favorites': favorites,
        'preferences': preferences,
        'history_stats': history_stats,
    }
    return render(request, 'adoption/profile.html', context)

@login_required
def edit_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('user_profile')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'adoption/edit_profile.html', {'form': form})

@login_required
def add_favorite(request):
    if request.method == 'POST':
        form = AddFavoriteForm(request.POST)
        if form.is_valid():
            favorite = form.save(commit=False)
            favorite.user = request.user
            favorite.save()
            messages.success(request, 'Pet added to favorites!')
            return redirect('user_profile')
    else:
        form = AddFavoriteForm()
    return render(request, 'adoption/add_favorite.html', {'form': form})