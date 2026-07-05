

from django.shortcuts import render, redirect
from .forms import RegistrationForm, LoginForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Profile


@login_required(login_url='login')
def home(request):
    return render(request, 'home.html')


def register_view(request):

    form = RegistrationForm()

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            return redirect('login')

    context = {
        'form': form
    }

    return render(request, 'register.html', context)


def Login(request):

    form = LoginForm()

    if request.method == "POST":

        form = LoginForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                email=email,
                password=password
            )

            if user is not None:

                login(request, user)

                return redirect('home')

            else:
                form.add_error(None, "Invalid email or password.")

    context = {
        'form': form
    }

    return render(request, 'login.html', context)


@login_required(login_url='login')
def logout_view(request):

    logout(request)

    return redirect('login')


@login_required(login_url='login')
def profile(request):

    profile = Profile.objects.get(user=request.user)

    if request.method == "POST":

        profile.bio = request.POST.get('bio')
        profile.age = request.POST.get('age')
        profile.single_status = request.POST.get('single_status') == "on"
        profile.pronounce = request.POST.get('pronounce')

        if request.FILES.get('profile_pic'):
            profile.profile_pic = request.FILES.get('profile_pic')

        profile.save()

        return redirect('profile')

    context = {
        'profile': profile
    }

    return render(request, 'profile.html', context)