import re
from django import forms
from .models import EligibilityAssessment, DogDonor, BloodDonation, BloodDonationRequest, VeterinaryClinic, EligibilityPolicy
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, timedelta


STATE_CHOICES = [
    ('',    'Select state'),
    ('NSW', 'New South Wales'),
    ('VIC', 'Victoria'),
    ('QLD', 'Queensland'),
    ('SA',  'South Australia'),
    ('WA',  'Western Australia'),
    ('TAS', 'Tasmania'),
    ('NT',  'Northern Territory'),
    ('ACT', 'Australian Capital Territory'),
]


class CreateStaffAdminForm(forms.Form):
    ROLE_CHOICES = [
        ('staff', 'Authorised Staff'),
        ('admin', 'Administrator'),
    ]

    first_name       = forms.CharField(max_length=50)
    last_name        = forms.CharField(max_length=50)
    email            = forms.EmailField()
    role             = forms.ChoiceField(choices=ROLE_CHOICES)
    password         = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean_first_name(self):
        value = self.cleaned_data['first_name'].strip()
        if not re.match(r'^[a-zA-Z]{2,50}$', value):
            raise forms.ValidationError('First name must be 2–50 alphabetic characters.')
        return value

    def clean_last_name(self):
        value = self.cleaned_data['last_name'].strip()
        if not re.match(r'^[a-zA-Z]{2,50}$', value):
            raise forms.ValidationError('Last name must be 2–50 alphabetic characters.')
        return value

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean_password(self):
        value = self.cleaned_data['password']
        if len(value) < 8:
            raise forms.ValidationError('Password must be at least 8 characters.')
        if not re.search(r'[A-Z]', value):
            raise forms.ValidationError('Password must include at least one uppercase letter.')
        if not re.search(r'[a-z]', value):
            raise forms.ValidationError('Password must include at least one lowercase letter.')
        if not re.search(r'[0-9]', value):
            raise forms.ValidationError('Password must include at least one number.')
        if not re.search(r'[^a-zA-Z0-9]', value):
            raise forms.ValidationError('Password must include at least one special character.')
        return value

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm  = cleaned_data.get('confirm_password')
        if password and confirm and password != confirm:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data


class DogOwnerProfileForm(forms.Form):
    first_name = forms.CharField(max_length=50)
    last_name  = forms.CharField(max_length=50)
    email      = forms.EmailField()
    mobile     = forms.CharField(max_length=10)
    street     = forms.CharField(max_length=100)
    suburb     = forms.CharField(max_length=50)
    state      = forms.ChoiceField(choices=STATE_CHOICES)
    postcode   = forms.CharField(max_length=4)

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._user = user

    def clean_first_name(self):
        value = self.cleaned_data['first_name'].strip()
        if not re.match(r'^[a-zA-Z]{2,50}$', value):
            raise forms.ValidationError('First name must be 2–50 alphabetic characters.')
        return value

    def clean_last_name(self):
        value = self.cleaned_data['last_name'].strip()
        if not re.match(r'^[a-zA-Z]{2,50}$', value):
            raise forms.ValidationError('Last name must be 2–50 alphabetic characters.')
        return value

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        qs = User.objects.filter(username=email)
        if self._user:
            qs = qs.exclude(pk=self._user.pk)
        if qs.exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean_mobile(self):
        value = self.cleaned_data['mobile'].strip()
        if not re.match(r'^04\d{8}$', value):
            raise forms.ValidationError('Mobile must start with 04 and be 10 digits.')
        return value

    def clean_state(self):
        value = self.cleaned_data['state']
        if not value:
            raise forms.ValidationError('Please select a state.')
        return value

    def clean_postcode(self):
        value = self.cleaned_data['postcode'].strip()
        if not re.match(r'^\d{4}$', value):
            raise forms.ValidationError('Postcode must be exactly 4 digits.')
        return value


class UpdatePasswordForm(forms.Form):
    current_password     = forms.CharField(widget=forms.PasswordInput)
    new_password         = forms.CharField(widget=forms.PasswordInput)
    confirm_new_password = forms.CharField(widget=forms.PasswordInput)

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._user = user

    def clean_current_password(self):
        value = self.cleaned_data['current_password']
        if self._user and not self._user.check_password(value):
            raise forms.ValidationError('Current password is incorrect.')
        return value

    def clean_new_password(self):
        value = self.cleaned_data['new_password']
        if len(value) < 8:
            raise forms.ValidationError('Password must be at least 8 characters.')
        if not re.search(r'[A-Z]', value):
            raise forms.ValidationError('Password must include at least one uppercase letter.')
        if not re.search(r'[a-z]', value):
            raise forms.ValidationError('Password must include at least one lowercase letter.')
        if not re.search(r'[0-9]', value):
            raise forms.ValidationError('Password must include at least one number.')
        if not re.search(r'[^a-zA-Z0-9]', value):
            raise forms.ValidationError('Password must include at least one special character.')
        return value

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm      = cleaned_data.get('confirm_new_password')
        if new_password and confirm and new_password != confirm:
            self.add_error('confirm_new_password', 'Passwords do not match.')
        return cleaned_data


class AssignPermissionsForm(forms.Form):
    manage_donor_registrations     = forms.BooleanField(required=False)
    manage_eligibility_assessments = forms.BooleanField(required=False)
    manage_donation_requests       = forms.BooleanField(required=False)
    perform_donor_clinic_matching  = forms.BooleanField(required=False)


class VetClinicRegistrationForm(forms.Form):
    clinic_name            = forms.CharField(max_length=100)
    clinic_contact_details = forms.CharField(max_length=200)
    email                  = forms.EmailField()
    password               = forms.CharField(widget=forms.PasswordInput)
    confirm_password       = forms.CharField(widget=forms.PasswordInput)

    def clean_clinic_name(self):
        value = self.cleaned_data['clinic_name'].strip()
        if len(value) < 2:
            raise forms.ValidationError('Clinic name must be at least 2 characters.')
        return value

    def clean_clinic_contact_details(self):
        value = self.cleaned_data['clinic_contact_details'].strip()
        phone_pattern = r'^0[0-9]{9}$'
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not (re.match(phone_pattern, value) or re.match(email_pattern, value)):
            raise forms.ValidationError('Enter a valid Australian phone number (e.g. 0298765432) or email address.')
        return value

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean_password(self):
        value = self.cleaned_data['password']
        if len(value) < 8:
            raise forms.ValidationError('Password must be at least 8 characters.')
        if not re.search(r'[A-Z]', value):
            raise forms.ValidationError('Password must include at least one uppercase letter.')
        if not re.search(r'[a-z]', value):
            raise forms.ValidationError('Password must include at least one lowercase letter.')
        if not re.search(r'[0-9]', value):
            raise forms.ValidationError('Password must include at least one number.')
        if not re.search(r'[^a-zA-Z0-9]', value):
            raise forms.ValidationError('Password must include at least one special character.')
        return value

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm  = cleaned_data.get('confirm_password')
        if password and confirm and password != confirm:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data


class DogDonorRegistrationForm(forms.Form):
    GENDER_CHOICES = [
        ('',       'Select gender'),
        ('male',   'Male'),
        ('female', 'Female'),
    ]

    BLOOD_TYPE_CHOICES = [
        ('',        'Unknown'),
        ('DEA 1.1+', 'DEA 1.1+'),
        ('DEA 1.1-', 'DEA 1.1-'),
        ('DEA 1.2+', 'DEA 1.2+'),
        ('DEA 1.2-', 'DEA 1.2-'),
        ('DEA 3',    'DEA 3'),
        ('DEA 4',    'DEA 4'),
        ('DEA 5',    'DEA 5'),
        ('DEA 7',    'DEA 7'),
    ]

    dog_name           = forms.CharField(max_length=30)
    breed              = forms.CharField(max_length=50)
    age                = forms.IntegerField()
    weight             = forms.IntegerField()
    gender             = forms.ChoiceField(choices=GENDER_CHOICES)
    blood_type         = forms.ChoiceField(choices=BLOOD_TYPE_CHOICES, required=False)
    vaccination_status = forms.BooleanField()
    health_declaration = forms.BooleanField()

    def clean_dog_name(self):
        value = self.cleaned_data['dog_name'].strip()
        if not re.match(r'^[a-zA-Z ]{1,30}$', value):
            raise forms.ValidationError('Dog name must be 1–30 alphabetic characters.')
        return value

    def clean_breed(self):
        value = self.cleaned_data['breed'].strip()
        if not re.match(r'^[a-zA-Z ]{2,50}$', value):
            raise forms.ValidationError('Breed must be 2–50 alphabetic characters.')
        return value

    def clean_age(self):
        value = self.cleaned_data['age']
        if not 1 <= value <= 15:
            raise forms.ValidationError('Age must be between 1 and 15 years.')
        return value

    def clean_weight(self):
        value = self.cleaned_data['weight']
        if not 1 <= value <= 100:
            raise forms.ValidationError('Weight must be between 1 and 100 kg.')
        return value

    def clean_gender(self):
        value = self.cleaned_data['gender']
        if not value:
            raise forms.ValidationError('Please select a gender.')
        return value


class BloodDonationRequestForm(forms.Form):
    BLOOD_TYPE_CHOICES = [
        ('',         'Select blood type'),
        ('DEA 1.1+', 'DEA 1.1+'),
        ('DEA 1.1-', 'DEA 1.1-'),
        ('DEA 1.2+', 'DEA 1.2+'),
        ('DEA 1.2-', 'DEA 1.2-'),
        ('DEA 3',    'DEA 3'),
        ('DEA 4',    'DEA 4'),
        ('DEA 5',    'DEA 5'),
        ('DEA 7',    'DEA 7'),
    ]

    URGENCY_CHOICES = [
        ('',          'Select urgency level'),
        ('routine',   'Routine'),
        ('emergency', 'Emergency'),
    ]

    required_blood_type       = forms.ChoiceField(choices=BLOOD_TYPE_CHOICES)
    quantity_required         = forms.IntegerField()
    urgency_level             = forms.ChoiceField(choices=URGENCY_CHOICES)
    required_date             = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    additional_clinical_notes = forms.CharField(max_length=500, required=False, widget=forms.Textarea(attrs={'rows': 3}))

    def clean_required_blood_type(self):
        value = self.cleaned_data['required_blood_type']
        if not value:
            raise forms.ValidationError('Please select a blood type.')
        return value

    def clean_quantity_required(self):
        value = self.cleaned_data['quantity_required']
        if not 1 <= value <= 10:
            raise forms.ValidationError('Quantity must be between 1 and 10 units.')
        return value

    def clean_urgency_level(self):
        value = self.cleaned_data['urgency_level']
        if not value:
            raise forms.ValidationError('Please select an urgency level.')
        return value

    def clean_required_date(self):
        value = self.cleaned_data['required_date']
        if value < timezone.now().date():
            raise forms.ValidationError('Required date must be today or in the future.')
        return value


class DogOwnerRegistrationForm(forms.Form):
    first_name       = forms.CharField(max_length=50)
    last_name        = forms.CharField(max_length=50)
    mobile           = forms.CharField(max_length=10)
    email            = forms.EmailField()
    street           = forms.CharField(max_length=100)
    suburb           = forms.CharField(max_length=50)
    state            = forms.ChoiceField(choices=STATE_CHOICES)
    postcode         = forms.CharField(max_length=4)
    password         = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean_first_name(self):
        value = self.cleaned_data['first_name'].strip()
        if not re.match(r'^[a-zA-Z]{2,50}$', value):
            raise forms.ValidationError('First name must be 2–50 alphabetic characters.')
        return value

    def clean_last_name(self):
        value = self.cleaned_data['last_name'].strip()
        if not re.match(r'^[a-zA-Z]{2,50}$', value):
            raise forms.ValidationError('Last name must be 2–50 alphabetic characters.')
        return value

    def clean_mobile(self):
        value = self.cleaned_data['mobile'].strip()
        if not re.match(r'^04\d{8}$', value):
            raise forms.ValidationError('Mobile must start with 04 and be 10 digits.')
        return value

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean_state(self):
        value = self.cleaned_data['state']
        if not value:
            raise forms.ValidationError('Please select a state.')
        return value

    def clean_postcode(self):
        value = self.cleaned_data['postcode'].strip()
        if not re.match(r'^\d{4}$', value):
            raise forms.ValidationError('Postcode must be exactly 4 digits.')
        return value

    def clean_password(self):
        value = self.cleaned_data['password']
        if len(value) < 8:
            raise forms.ValidationError('Password must be at least 8 characters.')
        if not re.search(r'[A-Z]', value):
            raise forms.ValidationError('Password must include at least one uppercase letter.')
        if not re.search(r'[a-z]', value):
            raise forms.ValidationError('Password must include at least one lowercase letter.')
        if not re.search(r'[0-9]', value):
            raise forms.ValidationError('Password must include at least one number.')
        if not re.search(r'[^a-zA-Z0-9]', value):
            raise forms.ValidationError('Password must include at least one special character.')
        return value

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm  = cleaned_data.get('confirm_password')
        if password and confirm and password != confirm:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data
    
class EligibilityAssessmentForm(forms.ModelForm):
    class Meta:
        model = EligibilityAssessment
        fields = ['dog',
                  'eligibility_status',
                  'reason_for_ineligibility',
                  'next_eligible_date',
                  'decision_notes',
                  'assessment_date'
                  ]
        
    owner = forms.ModelChoiceField(
        queryset=User.objects.filter(customuserprofile__role='dog_owner').order_by('username'),
        label="Dog Owner",
        empty_label="Select an owner: ",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
        
    dog = forms.ModelChoiceField(
        queryset=DogDonor.objects.none(),
        label = "Dog",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['eligibility_status'].choices = [
            ('', '** Select Status **'),
            ('eligible', 'Eligible'),
            ('temp_ineligible', 'Temporary Ineligible'),
            ('perm_ineligible', 'Permanently Ineligible')
        ]
        self.fields['next_eligible_date'].required = False
        self.fields['assessment_date'].required = True
        

            
    def clean_assessment_date(self):
        assessment_date = self.cleaned_data.get('assessment_date')
        if assessment_date and assessment_date > date.today():
            raise forms.ValidationError('Assessment date cannot be in the future')  
        return assessment_date   
            
    def clean(self):
        cleaned_data = super().clean()
        status = cleaned_data.get('eligibility_status')
        reason = cleaned_data.get('reason_for_ineligibility')
        next_date = cleaned_data.get('next_eligible_date')
        
        if status in ('temp_ineligible', 'perm_ineligible'):
            if not reason or len(reason) < 5:
                self.add_error('reason_for_ineligibility', 'Please provide a reason (5 characters or more)')
                
        if status == 'temp_ineligible':
            if not next_date:
                self.add_error('next_eligible_date', 'Please provide an eligible date for a dog that is marked temporarily ineligible')
            elif next_date <= date.today():
                self.add_error('next_eligible_date', 'Please give a valid date in the future if the dog is temporarily ineligible.')

        return cleaned_data


class BloodDonationForm(forms.Form):
    DONATION_OUTCOME_CHOICES = [
        ('', 'Select outcome'),
        ('successful', 'Successful'),
        ('complications', 'Complications'),
        ('incomplete', 'Incomplete'),
    ]

    dog = forms.ModelChoiceField(
        queryset=DogDonor.objects.filter(eligibility_status='eligible'),
        label="Donor Dog",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    request = forms.ModelChoiceField(
        queryset=BloodDonationRequest.objects.filter(request_status='matched'),
        label="Blood Request",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['dog'].label_from_instance = lambda d: f"{d.dog_name} — {d.blood_type} (owner: {d.owner.get_full_name() or d.owner.username})"
        self.fields['request'].label_from_instance = lambda r: f"{r.clinic.clinic_name} — {r.required_blood_type} ({r.get_urgency_level_display()}) by {r.required_date.strftime('%d %b %Y')}"
    donation_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label="Donation Date"
    )
    receiving_clinic = forms.ModelChoiceField(
        queryset=VeterinaryClinic.objects.all(),
        label="Receiving Clinic",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    volume_donated = forms.IntegerField(
        min_value=1,
        max_value=500,
        label="Volume Donated (ml)",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    donation_outcome = forms.ChoiceField(
        choices=DONATION_OUTCOME_CHOICES,
        label="Donation Outcome",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    recovery_period_end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label="Recovery Period End Date",
        help_text="Date when the dog can donate again"
    )
    post_donation_notes = forms.CharField(
        max_length=500,
        required=False,
        label="Post-Donation Notes",
        widget=forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Record any notes or complications'}),
        help_text="Character limit: 500"
    )

    def clean_donation_date(self):
        value = self.cleaned_data.get('donation_date')
        if value and value > date.today():
            raise forms.ValidationError('Donation date cannot be in the future.')
        return value

    def clean_volume_donated(self):
        value = self.cleaned_data.get('volume_donated')
        if value and not 1 <= value <= 500:
            raise forms.ValidationError('Volume must be between 1 and 500 ml.')
        return value

    def clean_donation_outcome(self):
        value = self.cleaned_data.get('donation_outcome')
        if not value:
            raise forms.ValidationError('Please select a donation outcome.')
        return value

    def clean_recovery_period_end_date(self):
        value = self.cleaned_data.get('recovery_period_end_date')
        if value and value < date.today():
            raise forms.ValidationError('Recovery period end date must be today or in the future.')
        return value

    def clean_post_donation_notes(self):
        value = self.cleaned_data.get('post_donation_notes', '').strip()
        if len(value) > 500:
            raise forms.ValidationError('Notes must be 500 characters or fewer.')
        return value

    def clean(self):
        cleaned_data = super().clean()
        outcome = cleaned_data.get('donation_outcome')
        notes = cleaned_data.get('post_donation_notes', '').strip()
        if outcome in ('complications', 'incomplete') and not notes:
            self.add_error('post_donation_notes', 'Notes are required when outcome is complications or incomplete.')
        return cleaned_data




class EligibilityPolicyForm(forms.ModelForm):
    class Meta:
        model = EligibilityPolicy
        fields = ['policy_name', 'policy_description']
        widgets = {
            'policy_name': forms.TextInput(attrs={'class': 'form-control'}),
            'policy_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

    def clean_policy_name(self):
        value = self.cleaned_data.get('policy_name', '').strip()
        if not value:
            raise forms.ValidationError('Policy name is required.')
        return value

    def clean_policy_description(self):
        value = self.cleaned_data.get('policy_description', '').strip()
        if not value:
            raise forms.ValidationError('Policy description is required.')
        return value
