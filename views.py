
from django.shortcuts import render

def home(request):
    return render(request, 'adoption/home.html')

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
    # Do your logout logic here if you’re using auth
    return redirect("home")

# ---------------------------
# USER PROFILE PAGE
# ---------------------------
def user_profile(request):
    # normally you’d pull this from the DB; for now it’s static demo data
    context = {
        "user_name": "Aw Aw",
        "tagline": "looking for my my soulmate",
        "email": "@rosmaryan",
        "phone": "+6399999***",
        "preferences": [
            "Dogs and Cats",
            "Energetic and adventurous",
            "Has a front and backyard with big fences",
            "Children in household",
        ],
        "history_stats": {
            "approved": 8,
            "pending": 3,
            "rejected": 1,
        },
    }
    return render(request, "adoption/profile.html", context)

