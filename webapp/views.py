import json
from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from .models import CustomUserProfile, VeterinaryClinic, StaffPermission, DogDonor, EligibilityAssessment, BloodDonation, Notification, BloodDonationRequest, EligibilityPolicy
from .forms import DogOwnerRegistrationForm, VetClinicRegistrationForm, CreateStaffAdminForm, AssignPermissionsForm, DogOwnerProfileForm, UpdatePasswordForm, DogDonorRegistrationForm, BloodDonationRequestForm, EligibilityAssessmentForm, BloodDonationForm, EligibilityPolicyForm
from .decorators import role_required, staff_permission_required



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


@login_required
def logout_view(request):
    logout(request)
    return redirect('index')


def index(request):
    return render(request, 'webapp/index.html')


def eligibility_requirements(request):
    policies = EligibilityPolicy.objects.all().order_by('policy_name')
    return render(request, 'webapp/eligibility_requirements.html', {'policies': policies})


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

@login_required
@role_required('admin', 'staff')
def get_dogs_by_owner(request, owner_id):
    dogs = DogDonor.objects.filter(owner_id=owner_id).values('id', 'dog_name')
    return JsonResponse(list(dogs), safe=False)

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


@role_required('admin')
def manage_staff(request):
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


@role_required('admin')
def assign_permissions(request, user_id):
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


@role_required('dog_owner')
def dog_donor_rego(request):
    if request.method == 'POST':
        form = DogDonorRegistrationForm(request.POST)
        if form.is_valid():
            DogDonor.objects.create(
                owner=request.user,
                dog_name=form.cleaned_data['dog_name'],
                breed=form.cleaned_data['breed'],
                age=form.cleaned_data['age'],
                weight=form.cleaned_data['weight'],
                gender=form.cleaned_data['gender'],
                blood_type=form.cleaned_data['blood_type'],
                vaccination_status=form.cleaned_data['vaccination_status'],
                health_declaration=form.cleaned_data['health_declaration'],
                health_status='Good',
                eligibility_status='pending',
                suspension_status=False,
            )
            messages.success(request, f"{form.cleaned_data['dog_name']} has been registered successfully.")
            return redirect('dog_donor_rego')
    else:
        form = DogDonorRegistrationForm()
    return render(request, 'webapp/dog_donor_rego.html', {'form': form})


@role_required('dog_owner')
def view_eligibility(request):
    STATUS_CSS = {
        'eligible':       'eligible',
        'temp_ineligible': 'temp',
        'perm_ineligible': 'perm',
        'pending':         'pending',
    }

    dogs = DogDonor.objects.filter(owner=request.user)
    dog_data = {}
    for dog in dogs:
        latest = EligibilityAssessment.objects.filter(dog=dog).order_by('-assessment_date').first()
        donations = BloodDonation.objects.filter(dog=dog).select_related('receiving_clinic').order_by('donation_date')
        dog_data[str(dog.id)] = {
            'name':         dog.dog_name,
            'status':       STATUS_CSS.get(dog.eligibility_status, 'pending'),
            'statusText':   dog.get_eligibility_status_display(),
            'statusReason': latest.reason_for_ineligibility if latest else '',
            'lastAssessment': latest.assessment_date.strftime('%d/%m/%Y') if latest else 'Not yet assessed',
            'assessedBy':   latest.assessed_by.get_full_name() if latest else '',
            'nextEligible': dog.next_eligible_date.strftime('%d/%m/%Y') if dog.next_eligible_date else 'N/A',
            'history': [
                {
                    'date':   d.donation_date.strftime('%d/%m/%Y'),
                    'clinic': d.receiving_clinic.clinic_name,
                    'volume': f'{d.volume_donated}ml',
                }
                for d in donations
            ],
        }

    return render(request, 'webapp/view_eligibility.html', {
        'dogs': dogs,
        'dog_data_json': json.dumps(dog_data),
    })


@role_required('dog_owner')
def owner_profile(request):
    profile = request.user.customuserprofile

    contact_form = DogOwnerProfileForm(user=request.user, initial={
        'first_name': request.user.first_name,
        'last_name':  request.user.last_name,
        'email':      request.user.email,
        'mobile':     profile.mobile,
        'street':     profile.street,
        'suburb':     profile.suburb,
        'state':      profile.state,
        'postcode':   profile.postcode,
    })
    password_form = UpdatePasswordForm(user=request.user)

    if request.method == 'POST':
        if 'update_contact' in request.POST:
            contact_form = DogOwnerProfileForm(request.POST, user=request.user)
            if contact_form.is_valid():
                new_email = contact_form.cleaned_data['email']
                request.user.first_name = contact_form.cleaned_data['first_name']
                request.user.last_name  = contact_form.cleaned_data['last_name']
                request.user.email      = new_email
                request.user.username   = new_email
                request.user.save()
                profile.mobile   = contact_form.cleaned_data['mobile']
                profile.street   = contact_form.cleaned_data['street']
                profile.suburb   = contact_form.cleaned_data['suburb']
                profile.state    = contact_form.cleaned_data['state']
                profile.postcode = contact_form.cleaned_data['postcode']
                profile.save()
                messages.success(request, 'Contact details updated successfully.')
                return redirect('owner_profile')

        elif 'update_password' in request.POST:
            password_form = UpdatePasswordForm(request.POST, user=request.user)
            if password_form.is_valid():
                request.user.set_password(password_form.cleaned_data['new_password'])
                request.user.save()
                update_session_auth_hash(request, request.user)
                messages.success(request, 'Password updated successfully.')
                return redirect('owner_profile')

    return render(request, 'webapp/owner_profile.html', {
        'contact_form': contact_form,
        'password_form': password_form,
    })


@role_required('vet_clinic')
def blood_donation_request(request):
    clinic = request.user.veterinaryclinic
    form = BloodDonationRequestForm()

    if request.method == 'POST':
        form = BloodDonationRequestForm(request.POST)
        if form.is_valid():
            BloodDonationRequest.objects.create(
                clinic=clinic,
                required_blood_type=form.cleaned_data['required_blood_type'],
                quantity_required=form.cleaned_data['quantity_required'],
                urgency_level=form.cleaned_data['urgency_level'],
                required_date=form.cleaned_data['required_date'],
                additional_clinical_notes=form.cleaned_data['additional_clinical_notes'],
            )
            messages.success(request, 'Blood donation request submitted successfully.')
            return redirect('clinic_requests')

    return render(request, 'webapp/blood_donation_request.html', {
        'form': form,
        'clinic': clinic,
    })


@role_required('vet_clinic')
def clinic_requests(request):
    clinic = request.user.veterinaryclinic
    requests_list = BloodDonationRequest.objects.filter(clinic=clinic).order_by('-required_date')
    return render(request, 'webapp/clinic_requests.html', {
        'requests': requests_list,
        'clinic': clinic,
    })


@staff_permission_required('manage_eligibility_assessments')
def eligibility_assessment(request):
    if request.method == 'POST':
        form = EligibilityAssessmentForm(request.POST)
        owner_id = request.POST.get('owner')
        if owner_id:
            form.fields['dog'].queryset = DogDonor.objects.filter(owner_id=owner_id)
        if form.is_valid():
            EligibilityAssessment.objects.create(
                dog = form.cleaned_data['dog'],
                assessed_by = request.user,
                eligibility_status = form.cleaned_data['eligibility_status'],
                assessment_date = form.cleaned_data['assessment_date'],
                reason_for_ineligibility = form.cleaned_data['reason_for_ineligibility'],
                next_eligible_date = form.cleaned_data['next_eligible_date'],
                decision_notes = form.cleaned_data['decision_notes']    
            )
            
            dog = form.cleaned_data['dog']
            dog.eligibility_status = form.cleaned_data['eligibility_status']
            if dog.eligibility_status == 'temp_ineligible':
                dog.suspension_status = True
                dog.next_eligible_date = form.cleaned_data['next_eligible_date']
            elif dog.eligibility_status == 'perm_ineligible':
                dog.suspension_status = True
                dog.next_eligible_date = None
            else:
                dog.suspension_status = False
            
            dog.save()

            status_display = dog.get_eligibility_status_display()
            msg = f'The eligibility status of {dog.dog_name} has been updated to {status_display}.'
            if dog.eligibility_status == 'temp_ineligible' and dog.next_eligible_date:
                msg += f' Next eligible date: {dog.next_eligible_date.strftime("%d/%m/%Y")}.'
            Notification.objects.create(
                user=dog.owner,
                related_dog=dog,
                notification_type='eligibility_update',
                message=msg,
            )

            messages.success(request, 'Assessment recorded successfully.')
            return redirect('eligibility_assessment')
    else:
        form = EligibilityAssessmentForm()
    return render(request, 'webapp/eligibility_assessment.html', {'form': form})


@staff_permission_required('perform_donor_clinic_matching')
def donor_clinic_matching(request):
    if request.method == 'POST':
        request_id = request.POST.get('donation_request')
        dog_id = request.POST.get('dog')
        if request_id and dog_id:
            donation_request = get_object_or_404(BloodDonationRequest, id=request_id)
            dog = get_object_or_404(DogDonor, id=dog_id)
            if dog.blood_type != donation_request.required_blood_type:
                messages.error(request, f'{dog.dog_name} has blood type {dog.blood_type} but the request requires {donation_request.required_blood_type}. Please select a compatible donor.')
            else:
                donation_request.matched_dog = dog
                donation_request.request_status = 'matched'
                donation_request.save()
                Notification.objects.create(
                    user=dog.owner,
                    related_dog=dog,
                    related_request=donation_request,
                    notification_type='donation_selection',
                    message=f'Your dog {dog.dog_name} has been selected to donate blood to {donation_request.clinic.clinic_name}.',
                )
                messages.success(request, f'{dog.dog_name} matched to request from {donation_request.clinic.clinic_name}. Owner notified.')
                return redirect('donor_clinic_matching')
        else:
            messages.error(request, 'Please select both a donation request and a donor dog.')

    pending_requests = BloodDonationRequest.objects.filter(request_status='pending').select_related('clinic').order_by('required_date')
    eligible_dogs = DogDonor.objects.filter(eligibility_status='eligible').select_related('owner')

    dog_data = {}
    for dog in eligible_dogs:
        dog_data[str(dog.id)] = {
            'name': dog.dog_name,
            'breed': dog.breed,
            'blood_type': dog.blood_type,
            'status': dog.get_eligibility_status_display(),
        }

    request_data = {}
    for req in pending_requests:
        request_data[str(req.id)] = {
            'required_blood_type': req.required_blood_type,
        }

    return render(request, 'webapp/donor_clinic_matching.html', {
        'pending_requests': pending_requests,
        'eligible_dogs': eligible_dogs,
        'dog_data_json': json.dumps(dog_data),
        'request_data_json': json.dumps(request_data),
    })


@staff_permission_required('manage_donation_requests')
def record_blood_donation(request):
    if request.method == 'POST':
        form = BloodDonationForm(request.POST)
        if form.is_valid():
            donation = BloodDonation.objects.create(
                dog=form.cleaned_data['dog'],
                request=form.cleaned_data['request'],
                donation_date=form.cleaned_data['donation_date'],
                receiving_clinic=form.cleaned_data['receiving_clinic'],
                volume_donated=form.cleaned_data['volume_donated'],
                donation_outcome=form.cleaned_data['donation_outcome'],
                recovery_period_end_date=form.cleaned_data['recovery_period_end_date'],
                post_donation_notes=form.cleaned_data['post_donation_notes'],
            )

            dog = donation.dog
            dog.next_eligible_date = form.cleaned_data['recovery_period_end_date']
            dog.eligibility_status = 'temp_ineligible'
            dog.save()

            Notification.objects.create(
                user=dog.owner,
                related_dog=dog,
                related_request=form.cleaned_data['request'],
                notification_type='eligibility_update',
                message=f'{dog.dog_name} is now temporarily ineligible following their donation on {form.cleaned_data["donation_date"].strftime("%d/%m/%Y")}. Next eligible date: {form.cleaned_data["recovery_period_end_date"].strftime("%d/%m/%Y")}.',
            )

            blood_request = form.cleaned_data['request']
            blood_request.request_status = 'fulfilled'
            blood_request.save()

            Notification.objects.create(
                user=dog.owner,
                related_dog=dog,
                related_request=form.cleaned_data['request'],
                notification_type='donation_outcome',
                message=f'Donation from {dog.dog_name} on {form.cleaned_data["donation_date"].strftime("%d/%m/%Y")} has been recorded as {form.cleaned_data["donation_outcome"]}.'
            )

            messages.success(request, 'Blood donation recorded successfully.')
            return redirect('record_blood_donation')
    else:
        form = BloodDonationForm()

    dog_data = {}
    for dog in DogDonor.objects.filter(eligibility_status='eligible'):
        dog_data[str(dog.id)] = {'blood_type': dog.blood_type}

    request_data = {}
    for req in BloodDonationRequest.objects.filter(request_status='matched').select_related('clinic'):
        request_data[str(req.id)] = {'required_blood_type': req.required_blood_type}

    return render(request, 'webapp/record_blood_donation.html', {
        'form': form,
        'dog_data_json': json.dumps(dog_data),
        'request_data_json': json.dumps(request_data),
    })



@staff_permission_required('manage_donor_registrations')
def approve_donor_dogs(request):
    if request.method == 'POST':
        dog_id = request.POST.get('dog_id')
        dog = get_object_or_404(DogDonor, id=dog_id, eligibility_status='pending')
        dog.eligibility_status = 'eligible'
        dog.save()
        EligibilityAssessment.objects.create(
            dog=dog,
            assessed_by=request.user,
            eligibility_status='eligible',
            assessment_date=date.today(),
        )
        messages.success(request, f'{dog.dog_name} has been approved as an eligible donor.')
        return redirect('approve_donor_dogs')

    pending_dogs = DogDonor.objects.filter(eligibility_status='pending').select_related('owner')
    return render(request, 'webapp/approve_donor_dogs.html', {'pending_dogs': pending_dogs})


@role_required('staff', 'admin')
def donor_dogs_list(request):
    blood_type = request.GET.get('blood_type', '')
    eligibility_status = request.GET.get('eligibility_status', '')

    dogs = DogDonor.objects.select_related('owner').order_by('dog_name')
    if blood_type:
        dogs = dogs.filter(blood_type=blood_type)
    if eligibility_status:
        dogs = dogs.filter(eligibility_status=eligibility_status)

    from .models import BLOOD_TYPE_CHOICES, ELIGIBILITY_STATUS_CHOICES
    return render(request, 'webapp/donor_dogs_list.html', {
        'dogs': dogs,
        'blood_type_choices': BLOOD_TYPE_CHOICES,
        'eligibility_status_choices': ELIGIBILITY_STATUS_CHOICES,
        'selected_blood_type': blood_type,
        'selected_eligibility_status': eligibility_status,
    })


@role_required('staff', 'admin')
def donor_dog_detail(request, dog_id):
    dog = get_object_or_404(DogDonor, id=dog_id)
    assessments = EligibilityAssessment.objects.filter(dog=dog).select_related('assessed_by').order_by('-assessment_date')
    donations = BloodDonation.objects.filter(dog=dog).select_related('receiving_clinic').order_by('-donation_date')
    return render(request, 'webapp/donor_dog_detail.html', {
        'dog': dog,
        'assessments': assessments,
        'donations': donations,
    })


@role_required('vet_clinic')
def search_donors(request):
    blood_type = request.GET.get('blood_type', '')

    dogs = DogDonor.objects.filter(eligibility_status='eligible').order_by('dog_name')
    if blood_type:
        dogs = dogs.filter(blood_type=blood_type)

    from .models import BLOOD_TYPE_CHOICES
    return render(request, 'webapp/search_donors.html', {
        'dogs': dogs,
        'blood_type_choices': BLOOD_TYPE_CHOICES,
        'selected_blood_type': blood_type,
    })


@role_required('dog_owner', 'vet_clinic')
def notifications(request):
    user_notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    unread_count = user_notifications.filter(read_status=False).count()
    user_notifications.filter(read_status=False).update(read_status=True)
    return render(request, 'webapp/notifications.html', {
        'notifications': user_notifications,
        'unread_count': unread_count,
    })


@role_required('admin')
def eligibility_policies(request):
    if request.method == 'POST':
        form = EligibilityPolicyForm(request.POST)
        if form.is_valid():
            policy = form.save(commit=False)
            policy.updated_by = request.user
            policy.save()
            messages.success(request, 'Policy added successfully.')
            return redirect('eligibility_policies')
    else:
        form = EligibilityPolicyForm()

    policies = EligibilityPolicy.objects.all().order_by('policy_name')
    return render(request, 'webapp/eligibility_policies.html', {
        'form': form,
        'policies': policies,
    })


@role_required('admin')
def edit_policy(request, policy_id):
    policy = get_object_or_404(EligibilityPolicy, id=policy_id)
    if request.method == 'POST':
        form = EligibilityPolicyForm(request.POST, instance=policy)
        if form.is_valid():
            updated = form.save(commit=False)
            updated.updated_by = request.user
            updated.save()
            messages.success(request, 'Policy updated successfully.')
            return redirect('eligibility_policies')
    else:
        form = EligibilityPolicyForm(instance=policy)

    return render(request, 'webapp/edit_policy.html', {
        'form': form,
        'policy': policy,
    })


@role_required('admin')
def delete_policy(request, policy_id):
    policy = get_object_or_404(EligibilityPolicy, id=policy_id)
    if request.method == 'POST':
        policy.delete()
        messages.success(request, 'Policy deleted.')
        return redirect('eligibility_policies')
    return render(request, 'webapp/delete_policy.html', {'policy': policy})


@staff_permission_required('manage_donation_requests')
def all_donation_requests(request):
    status_filter = request.GET.get('status', '')
    requests_qs = BloodDonationRequest.objects.select_related('clinic').order_by('-required_date')
    if status_filter:
        requests_qs = requests_qs.filter(request_status=status_filter)
    return render(request, 'webapp/all_donation_requests.html', {
        'requests': requests_qs,
        'status_filter': status_filter,
        'status_choices': BloodDonationRequest.REQUEST_STATUS_CHOICES,
    })


@staff_permission_required('manage_donation_requests')
def donation_request_detail(request, request_id):
    donation_request = get_object_or_404(BloodDonationRequest, id=request_id)
    return render(request, 'webapp/donation_request_detail.html', {
        'donation_request': donation_request,
    })


@staff_permission_required('manage_donation_requests')
def approve_donation_request(request, request_id):
    donation_request = get_object_or_404(BloodDonationRequest, id=request_id)
    if request.method == 'POST' and donation_request.request_status == 'pending':
        donation_request.request_status = 'matched'
        donation_request.save()
        Notification.objects.create(
            user=donation_request.clinic.user,
            related_request=donation_request,
            notification_type='request_approved',
            message=f'Your blood donation request for {donation_request.required_blood_type} ({donation_request.urgency_level}) required by {donation_request.required_date.strftime("%d/%m/%Y")} has been approved.',
        )
        messages.success(request, 'Request approved and clinic notified.')
    return redirect('donation_request_detail', request_id=request_id)


@staff_permission_required('manage_donation_requests')
def reject_donation_request(request, request_id):
    donation_request = get_object_or_404(BloodDonationRequest, id=request_id)
    if request.method == 'POST' and donation_request.request_status == 'pending':
        donation_request.request_status = 'cancelled'
        donation_request.save()
        Notification.objects.create(
            user=donation_request.clinic.user,
            related_request=donation_request,
            notification_type='request_rejected',
            message=f'Your blood donation request for {donation_request.required_blood_type} ({donation_request.urgency_level}) required by {donation_request.required_date.strftime("%d/%m/%Y")} has been rejected.',
        )
        messages.success(request, 'Request rejected and clinic notified.')
    return redirect('donation_request_detail', request_id=request_id)


@staff_permission_required('manage_donation_requests')
def defer_donation_request(request, request_id):
    donation_request = get_object_or_404(BloodDonationRequest, id=request_id)
    if request.method == 'POST' and donation_request.request_status == 'pending':
        donation_request.request_status = 'deferred'
        donation_request.save()
        Notification.objects.create(
            user=donation_request.clinic.user,
            related_request=donation_request,
            notification_type='request_deferred',
            message=f'Your blood donation request for {donation_request.required_blood_type} ({donation_request.urgency_level}) required by {donation_request.required_date.strftime("%d/%m/%Y")} has been deferred.',
        )
        messages.success(request, 'Request deferred and clinic notified.')
    return redirect('donation_request_detail', request_id=request_id)
