from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import CustomUserProfile, VeterinaryClinic
from .forms import DogOwnerRegistrationForm, VetClinicRegistrationForm


def _redirect_by_role(user):
    if user.is_superuser:
        return redirect('index')
    try:
        role = user.customuserprofile.role
        if role == 'admin':
            return redirect('index')
        elif role == 'staff':
            return redirect('index')
        elif role == 'dog_owner':
            return redirect('index')
        elif role == 'vet_clinic':
            return redirect('index')
    except Exception:
        pass
    return redirect('index')


def login_view(request):
    if request.user.is_authenticated:
        return _redirect_by_role(request.user)

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return _redirect_by_role(user)
        messages.error(request, 'Invalid email or password. Please try again.')

    return render(request, 'webapp/login.html')


def logout_view(request):
    logout(request)
    return redirect('index')


def index(request):
    return render(request, 'webapp/index.html')

def dog_owner_rego(request):
    if request.method == 'POST':
        form = DogOwnerRegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['email'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
            )
            CustomUserProfile.objects.create(
                user=user,
                role='dog_owner',
                mobile=form.cleaned_data['mobile'],
                street=form.cleaned_data['street'],
                suburb=form.cleaned_data['suburb'],
                state=form.cleaned_data['state'],
                postcode=form.cleaned_data['postcode'],
            )
            messages.success(request, 'Account created successfully. Please log in.')
            return redirect('login')
    else:
        form = DogOwnerRegistrationForm()
    return render(request, 'webapp/dog_owner_rego.html', {'form': form})

def vet_clinic_rego(request):
    if request.method == 'POST':
        form = VetClinicRegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['email'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['clinic_name'],
            )
            CustomUserProfile.objects.create(
                user=user,
                role='vet_clinic',
            )
            VeterinaryClinic.objects.create(
                user=user,
                clinic_name=form.cleaned_data['clinic_name'],
                clinic_contact_details=form.cleaned_data['clinic_contact_details'],
            )
            messages.success(request, 'Clinic account created successfully. Please log in.')
            return redirect('login')
    else:
        form = VetClinicRegistrationForm()
    return render(request, 'webapp/vet_clinic_rego.html', {'form': form})


def dog_donor_rego(request):
    return render(request, 'webapp/dog_donor_rego.html')

def view_eligibility(request):
    return render(request, 'webapp/view_eligibility.html')

def blood_donation_request(request):
    return render(request, 'webapp/blood_donation_request.html')

def eligibility_assessment(request):
    return render(request, 'webapp/eligibility_assessment.html')

def donor_clinic_matching(request):
    return render(request, 'webapp/donor_clinic_matching.html')

def record_blood_donation(request):
    return render(request, 'webapp/record_blood_donation.html')
