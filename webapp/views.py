from django.shortcuts import render

def index(request):
    return render(request, 'webapp/index.html')

def dog_owner_rego(request):
    return render(request, 'webapp/dog_owner_rego.html')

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
