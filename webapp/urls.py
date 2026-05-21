from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('eligibility-requirements/', views.eligibility_requirements, name='eligibility_requirements'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dog-owner-rego/', views.dog_owner_rego, name='dog_owner_rego'),
    path('vet-clinic-rego/', views.vet_clinic_rego, name='vet_clinic_rego'),
    path('manage-staff/', views.manage_staff, name='manage_staff'),
    path('assign-permissions/<int:user_id>/', views.assign_permissions, name='assign_permissions'),
    path('dog-donor-rego/', views.dog_donor_rego, name='dog_donor_rego'),
    path('view-eligibility/', views.view_eligibility, name='view_eligibility'),
    path('owner-profile/', views.owner_profile, name='owner_profile'),
    path('blood-donation-request/', views.blood_donation_request, name='blood_donation_request'),
    path('eligibility-assessment/', views.eligibility_assessment, name='eligibility_assessment'),
    path('donor-clinic-matching/', views.donor_clinic_matching, name='donor_clinic_matching'),
    path('record-blood-donation/', views.record_blood_donation, name='record_blood_donation'),
    path('approve-donor-dogs/', views.approve_donor_dogs, name='approve_donor_dogs'),
    path('notifications/', views.notifications, name='notifications'),
    path('donor-dogs/', views.donor_dogs_list, name='donor_dogs_list'),
    path('donor-dogs/<int:dog_id>/', views.donor_dog_detail, name='donor_dog_detail'),
    path('search-donors/', views.search_donors, name='search_donors'),
    path('clinic-requests/', views.clinic_requests, name='clinic_requests'),
    path('get-dogs/<int:owner_id>/', views.get_dogs_by_owner, name='get_dogs_by_owner')
]
