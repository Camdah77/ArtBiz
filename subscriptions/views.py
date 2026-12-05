from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from .forms import UserUpdateForm, ProfileUpdateForm
from .models import UserProfile

def service_view(request):
    """Displays an overview of what ArtBiz offers"""
    return render(request, 'services.html')
    
@login_required
def edit_profile(request):
   
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "Your profile has been updated!")
            return redirect("dashboard") 
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    context = {
        "u_form": u_form,
        "p_form": p_form,
    }
    return render(request, "subscriptions/edit_profile.html", context)


@login_required
def delete_account(request):
    if request.method == "POST":
        user = request.user
        logout(request)  
        user.delete()  
        messages.success(request, "Your account and all associated data have been deleted.")
        return redirect("home") 

    return render(request, "subscriptions/delete_account.html")
