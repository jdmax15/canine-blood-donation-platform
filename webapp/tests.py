from datetime import date, timedelta

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from webapp.forms import BloodDonationRequestForm, DogOwnerRegistrationForm
from webapp.models import CustomUserProfile, DogDonor, StaffPermission


# ---------------------------------------------------------------------------
# Model tests
# ---------------------------------------------------------------------------

class DogDonorModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='owner@test.com',
            password='TestPass1!',
            first_name='Jane',
            last_name='Doe',
        )

    def test_dog_donor_fields_stored_correctly(self):
        dog = DogDonor.objects.create(
            owner=self.user,
            dog_name='Buddy',
            breed='Labrador',
            age=3,
            weight=30,
            gender='male',
            blood_type='DEA 1.1+',
            vaccination_status=True,
            health_declaration=True,
            health_status='Healthy',
            eligibility_status='eligible',
        )
        self.assertEqual(dog.dog_name, 'Buddy')
        self.assertEqual(dog.breed, 'Labrador')
        self.assertEqual(dog.age, 3)
        self.assertEqual(dog.weight, 30)
        self.assertEqual(dog.gender, 'male')
        self.assertEqual(dog.blood_type, 'DEA 1.1+')
        self.assertTrue(dog.vaccination_status)
        self.assertTrue(dog.health_declaration)
        self.assertEqual(dog.health_status, 'Healthy')
        self.assertEqual(dog.eligibility_status, 'eligible')
        self.assertFalse(dog.suspension_status)

    def test_dog_donor_owner_relationship(self):
        dog = DogDonor.objects.create(
            owner=self.user,
            dog_name='Max',
            breed='Beagle',
            age=5,
            weight=15,
            gender='male',
            vaccination_status=True,
            health_declaration=True,
            health_status='Good',
            eligibility_status='pending',
        )
        self.assertEqual(dog.owner, self.user)
        self.assertIn(dog, self.user.dogdonor_set.all())


# ---------------------------------------------------------------------------
# View tests
# ---------------------------------------------------------------------------

class LoginViewTest(TestCase):

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='user@test.com',
            password='TestPass1!',
        )
        CustomUserProfile.objects.create(user=self.user, role='dog_owner')

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_login_valid_credentials_redirects(self):
        response = self.client.post(reverse('login'), {
            'username': 'user@test.com',
            'password': 'TestPass1!',
        })
        self.assertRedirects(response, reverse('index'))


class DogOwnerRegoViewTest(TestCase):

    def setUp(self):
        self.client = Client()

    def test_dog_owner_rego_page_loads(self):
        response = self.client.get(reverse('dog_owner_rego'))
        self.assertEqual(response.status_code, 200)

    def test_dog_owner_rego_post_invalid_stays_on_form(self):
        response = self.client.post(reverse('dog_owner_rego'), {
            'first_name': '',
            'last_name': '',
            'email': 'notanemail',
            'mobile': '12345',
            'password': 'weak',
            'confirm_password': 'different',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['form'].is_valid())


class ApproveDonorDogsViewTest(TestCase):

    def setUp(self):
        self.client = Client()
        self.owner = User.objects.create_user(
            username='dogowner@test.com',
            password='TestPass1!',
        )
        CustomUserProfile.objects.create(user=self.owner, role='dog_owner')

    def test_approve_donor_dogs_redirects_unauthenticated(self):
        response = self.client.get(reverse('approve_donor_dogs'))
        self.assertRedirects(response, reverse('login'))

    def test_approve_donor_dogs_redirects_dog_owner(self):
        self.client.login(username='dogowner@test.com', password='TestPass1!')
        response = self.client.get(reverse('approve_donor_dogs'))
        self.assertRedirects(response, reverse('index'))


# ---------------------------------------------------------------------------
# Form tests
# ---------------------------------------------------------------------------

class DogOwnerRegistrationFormTest(TestCase):

    def _valid_data(self):
        return {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'mobile': '0412345678',
            'email': 'jane@example.com',
            'street': '10 Smith St',
            'suburb': 'Sydney',
            'state': 'NSW',
            'postcode': '2000',
            'password': 'TestPass1!',
            'confirm_password': 'TestPass1!',
        }

    def test_valid_registration_form(self):
        form = DogOwnerRegistrationForm(data=self._valid_data())
        self.assertTrue(form.is_valid())

    def test_invalid_registration_bad_mobile(self):
        data = self._valid_data()
        data['mobile'] = '123'
        form = DogOwnerRegistrationForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('mobile', form.errors)

    def test_invalid_registration_password_mismatch(self):
        data = self._valid_data()
        data['confirm_password'] = 'WrongPass9!'
        form = DogOwnerRegistrationForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('confirm_password', form.errors)


class BloodDonationRequestFormTest(TestCase):

    def _valid_data(self):
        return {
            'required_blood_type': 'DEA 1.1+',
            'quantity_required': 2,
            'urgency_level': 'routine',
            'required_date': (date.today() + timedelta(days=7)).isoformat(),
            'additional_clinical_notes': '',
        }

    def test_valid_blood_donation_request_form(self):
        form = BloodDonationRequestForm(data=self._valid_data())
        self.assertTrue(form.is_valid(), form.errors)

    def test_invalid_request_no_blood_type(self):
        data = self._valid_data()
        data['required_blood_type'] = ''
        form = BloodDonationRequestForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('required_blood_type', form.errors)

    def test_invalid_request_past_date(self):
        data = self._valid_data()
        data['required_date'] = (date.today() - timedelta(days=1)).isoformat()
        form = BloodDonationRequestForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('required_date', form.errors)
