from django.db import models
from django.contrib.auth.models import User


BLOOD_TYPE_CHOICES = [
    ('DEA 1.1+', 'DEA 1.1+'),
    ('DEA 1.1-', 'DEA 1.1-'),
    ('DEA 1.2+', 'DEA 1.2+'),
    ('DEA 1.2-', 'DEA 1.2-'),
    ('DEA 3',    'DEA 3'),
    ('DEA 4',    'DEA 4'),
    ('DEA 5',    'DEA 5'),
    ('DEA 7',    'DEA 7'),
]

ELIGIBILITY_STATUS_CHOICES = [
    ('pending',         'Pending Assessment'),
    ('eligible',        'Eligible'),
    ('temp_ineligible', 'Temporarily Ineligible'),
    ('perm_ineligible', 'Permanently Ineligible'),
]


class CustomUserProfile(models.Model):
    ROLE_CHOICES = [
        ('dog_owner',  'Dog Owner'),
        ('vet_clinic', 'Veterinary Clinic'),
        ('staff',      'Authorised Staff'),
        ('admin',      'Administrator'),
    ]

    user     = models.OneToOneField(User, on_delete=models.CASCADE)
    role     = models.CharField(max_length=20, choices=ROLE_CHOICES)
    mobile   = models.CharField(max_length=10, blank=True)
    street   = models.CharField(max_length=100, blank=True)
    suburb   = models.CharField(max_length=50, blank=True)
    state    = models.CharField(max_length=20, blank=True)
    postcode = models.CharField(max_length=4, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.role})"


class VeterinaryClinic(models.Model):
    user                   = models.OneToOneField(User, on_delete=models.CASCADE)
    clinic_name            = models.CharField(max_length=100)
    clinic_contact_details = models.CharField(max_length=200)

    def __str__(self):
        return self.clinic_name


class DogDonor(models.Model):
    GENDER_CHOICES = [
        ('male',   'Male'),
        ('female', 'Female'),
    ]

    owner              = models.ForeignKey(User, on_delete=models.CASCADE)
    dog_name           = models.CharField(max_length=30)
    breed              = models.CharField(max_length=50)
    age                = models.PositiveSmallIntegerField()
    weight             = models.PositiveSmallIntegerField()
    gender             = models.CharField(max_length=6, choices=GENDER_CHOICES)
    blood_type         = models.CharField(max_length=10, choices=BLOOD_TYPE_CHOICES, blank=True)
    vaccination_status = models.BooleanField()
    health_declaration = models.BooleanField()
    health_status      = models.CharField(max_length=50)
    eligibility_status = models.CharField(max_length=20, choices=ELIGIBILITY_STATUS_CHOICES)
    next_eligible_date = models.DateField(null=True, blank=True)
    suspension_status  = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.dog_name} (owner: {self.owner.get_full_name()})"


class EligibilityAssessment(models.Model):
    dog                      = models.ForeignKey(DogDonor, on_delete=models.CASCADE)
    assessed_by              = models.ForeignKey(User, on_delete=models.PROTECT)
    eligibility_status       = models.CharField(max_length=20, choices=ELIGIBILITY_STATUS_CHOICES)
    assessment_date          = models.DateField()
    reason_for_ineligibility = models.CharField(max_length=500, blank=True)
    next_eligible_date       = models.DateField(null=True, blank=True)
    decision_notes           = models.TextField(blank=True)

    def __str__(self):
        return f"Assessment of {self.dog.dog_name} on {self.assessment_date}"


class BloodDonationRequest(models.Model):
    URGENCY_CHOICES = [
        ('routine',   'Routine'),
        ('emergency', 'Emergency'),
    ]

    REQUEST_STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('matched',   'Matched'),
        ('fulfilled', 'Fulfilled'),
        ('cancelled', 'Cancelled'),
        ('deferred',  'Deferred'),
    ]

    clinic                    = models.ForeignKey(VeterinaryClinic, on_delete=models.CASCADE)
    required_blood_type       = models.CharField(max_length=10, choices=BLOOD_TYPE_CHOICES)
    quantity_required         = models.PositiveSmallIntegerField()
    urgency_level             = models.CharField(max_length=10, choices=URGENCY_CHOICES)
    required_date             = models.DateField()
    additional_clinical_notes = models.CharField(max_length=500, blank=True)
    request_status            = models.CharField(max_length=20, choices=REQUEST_STATUS_CHOICES, default='pending')
    matched_dog               = models.ForeignKey('DogDonor', null=True, blank=True, on_delete=models.SET_NULL, related_name='matched_requests')

    def __str__(self):
        return f"Request by {self.clinic.clinic_name} on {self.required_date} ({self.urgency_level})"


class DonorClinicMatch(models.Model):
    MATCH_STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('confirmed', 'Confirmed'),
        ('rejected',  'Rejected'),
    ]

    request                  = models.ForeignKey(BloodDonationRequest, on_delete=models.CASCADE)
    dog                      = models.ForeignKey(DogDonor, on_delete=models.CASCADE)
    matched_by               = models.ForeignKey(User, on_delete=models.PROTECT)
    eligibility_confirmation = models.BooleanField()
    notes                    = models.CharField(max_length=300, blank=True)
    match_status             = models.CharField(max_length=20, choices=MATCH_STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"Match: {self.dog.dog_name} → {self.request.clinic.clinic_name} ({self.match_status})"


class BloodDonation(models.Model):
    DONATION_OUTCOME_CHOICES = [
        ('successful',    'Successful'),
        ('complications', 'Complications'),
        ('incomplete',    'Incomplete'),
    ]

    dog                      = models.ForeignKey(DogDonor, on_delete=models.CASCADE)
    request                  = models.ForeignKey(BloodDonationRequest, on_delete=models.CASCADE)
    donation_date            = models.DateField()
    receiving_clinic         = models.ForeignKey(VeterinaryClinic, on_delete=models.PROTECT)
    volume_donated           = models.PositiveSmallIntegerField()
    post_donation_notes      = models.CharField(max_length=500, blank=True)
    recovery_period_end_date = models.DateField()
    donation_outcome         = models.CharField(max_length=20, choices=DONATION_OUTCOME_CHOICES)

    def __str__(self):
        return f"Donation by {self.dog.dog_name} on {self.donation_date}"


class Notification(models.Model):
    user            = models.ForeignKey(User, on_delete=models.CASCADE)
    related_dog     = models.ForeignKey(DogDonor, on_delete=models.SET_NULL, null=True, blank=True)
    related_request = models.ForeignKey(BloodDonationRequest, on_delete=models.SET_NULL, null=True, blank=True)
    notification_type = models.CharField(max_length=50)
    message           = models.TextField()
    created_at        = models.DateTimeField(auto_now_add=True)
    read_status       = models.BooleanField(default=False)

    def __str__(self):
        return f"Notification for {self.user.username}: {self.notification_type}"


class StaffPermission(models.Model):
    user                           = models.OneToOneField(User, on_delete=models.CASCADE)
    manage_donor_registrations     = models.BooleanField(default=False)
    manage_eligibility_assessments = models.BooleanField(default=False)
    manage_donation_requests       = models.BooleanField(default=False)
    perform_donor_clinic_matching  = models.BooleanField(default=False)

    def __str__(self):
        return f"Permissions for {self.user.get_full_name()}"


class EligibilityPolicy(models.Model):
    policy_name        = models.CharField(max_length=100)
    policy_description = models.TextField()
    updated_by         = models.ForeignKey(User, on_delete=models.PROTECT)
    updated_at         = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.policy_name
