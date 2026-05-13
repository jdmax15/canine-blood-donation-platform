from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import get_object_or_404
from .models import CustomUserProfile, VeterinaryClinic, StaffPermission
from .forms import DogOwnerRegistrationForm, VetClinicRegistrationForm, CreateStaffAdminForm, AssignPermissionsForm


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


def _is_admin(user):
    if user.is_superuser:
        return True
    try:
        return user.customuserprofile.role == 'admin'
    except Exception:
        return False


def manage_staff(request):
    if not _is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('index')

    form = CreateStaffAdminForm()

    if request.method == 'POST':
        form = CreateStaffAdminForm(request.POST)
        if form.is_valid():
            role = form.cleaned_data['role']
            new_user = User.objects.create_user(
                username=form.cleaned_data['email'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
            )
            CustomUserProfile.objects.create(user=new_user, role=role)
            if role == 'staff':
                StaffPermission.objects.create(user=new_user)
            messages.success(request, f'Account created for {new_user.get_full_name()}.')
            return redirect('manage_staff')

    staff_profiles = CustomUserProfile.objects.filter(
        role__in=['staff', 'admin']
    ).select_related('user')

    return render(request, 'webapp/manage_staff.html', {
        'form': form,
        'staff_profiles': staff_profiles,
    })


def assign_permissions(request, user_id):
    if not _is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('index')

    staff_user = get_object_or_404(User, id=user_id)
    permission, _ = StaffPermission.objects.get_or_create(user=staff_user)

    if request.method == 'POST':
        form = AssignPermissionsForm(request.POST)
        if form.is_valid():
            permission.manage_donor_registrations     = form.cleaned_data['manage_donor_registrations']
            permission.manage_eligibility_assessments = form.cleaned_data['manage_eligibility_assessments']
            permission.manage_donation_requests       = form.cleaned_data['manage_donation_requests']
            permission.perform_donor_clinic_matching  = form.cleaned_data['perform_donor_clinic_matching']
            permission.save()
            messages.success(request, f'Permissions updated for {staff_user.get_full_name()}.')
            return redirect('manage_staff')
    else:
        form = AssignPermissionsForm(initial={
            'manage_donor_registrations':     permission.manage_donor_registrations,
            'manage_eligibility_assessments': permission.manage_eligibility_assessments,
            'manage_donation_requests':       permission.manage_donation_requests,
            'perform_donor_clinic_matching':  permission.perform_donor_clinic_matching,
        })

    return render(request, 'webapp/assign_permissions.html', {
        'form': form,
        'staff_user': staff_user,
    })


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
