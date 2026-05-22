# Dwight's Doggy Donors

---

## Group Name

**PEN Group 4**

---

## Group Members

| Name             | Student ID |
|------------------|------------|
| Joel Maxwell     | 22173818   |
| Maximus Hunt     | 22198896   |
| Jazvir Dhadlie   | 22204025   |
| Dominic Fares    | 22186924   |

---

## Installation and Setup Instructions

1. Clone the repository:
   ```
   git clone https://github.com/WSU-COMP2021/groupproject-pen-group4.git
   ```
2. Create a virtual environment inside the project folder:
   ```
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - **Windows:** `.venv\Scripts\activate`
   - **macOS/Linux:** `source .venv/bin/activate`
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Apply database migrations:
   ```
   python manage.py migrate
   ```
6. Start the development server:
   ```
   python manage.py runserver
   ```
7. Open a browser and navigate to `http://127.0.0.1:8000/`

---

## User Guide

### Landing Page URL

`http://127.0.0.1:8000/`

### Main Web Pages

**Public**
- `/` — Home page and program overview
- `/login/` — Shared login page for all user types
- `/eligibility-requirements/` — View donor eligibility requirements
- `/dog-owner-rego/` — Register a new dog owner account
- `/vet-clinic-rego/` — Register a new veterinary clinic account

**Dog Owner**
- `/owner-profile/` — Update contact details and password
- `/dog-donor-rego/` — Enrol a dog into the blood donation program
- `/view-eligibility/` — View donation history, eligibility status, and next eligible date
- `/notifications/` — View notifications

**Veterinary Clinic**
- `/blood-donation-request/` — Submit a routine or emergency blood donation request
- `/clinic-requests/` — View submitted blood donation requests
- `/search-donors/` — Search donor dogs by blood type
- `/notifications/` — View notifications

**Authorised Staff**
- `/approve-donor-dogs/` — Approve or reject pending donor dog registrations
- `/donor-dogs/` — View all registered donor dogs
- `/donor-dogs/<id>/` — View detailed profile of a specific donor dog
- `/eligibility-assessment/` — Assess and record a donor dog's eligibility
- `/donor-clinic-matching/` — Match eligible donors to blood donation requests
- `/record-blood-donation/` — Record the outcome of a completed blood donation

**Administrator**
- `/manage-staff/` — Create staff and admin accounts
- `/assign-permissions/<id>/` — Assign permissions to staff members
- `/eligibility-policies/` — Define, edit, and delete donor eligibility policies

---

## User Credentials

| Name             | Email                       | Password     | Role               |
|------------------|-----------------------------|--------------|--------------------|
| admin            | admin@dog.com               | admin        | Superuser          |
| Dwight Schrute   | dwightschrute@gmail.com     | Par6Oho!     | Administrator      |
| West Sydney Vet  | wsv@gmail.com               | Par6Oho!     | Veterinary Clinic  |
| Sydney Vet       | sydneyvet@gmail.com         | Par6Oho!     | Veterinary Clinic  |
| John Smith       | johnsmith@gmail.com         | Par6Oho!     | Authorised Staff   |
| Joel Maxwell     | joel.maxwell15@gmail.com    | Par6Oho!     | Dog Owner          |
| Sam Dogman       | samdogman@gmail.com         | Dog123Oho!@# | Dog Owner          |

---

## Data Protection Measures

### Authentication and Authorisation
- All non-public pages require login via Django's `@login_required` decorator
- Role-based access control is enforced on every view using a custom `@role_required` decorator — dog owners, vet clinics, staff, and admins can only access pages appropriate to their role
- Individual Staff permissions (e.g. manage donor registrations, perform eligibility assessments) are enforced via a `@staff_permission_required` decorator backed by the `StaffPermission` model

### Password Security
- Passwords are never stored in plain text — Django's default PBKDF2 hashing is used
- Password validation requires a minimum of 8 characters, at least one uppercase letter, one lowercase letter, one digit, and one special character

### Owner Privacy
- Veterinary clinics searching for donors are shown dog and blood type information only — owner personal details (name, address, mobile) are never exposed to clinic users
- Dog owners can only view their own dogs and donation history

### CSRF Protection
- All POST forms are protected against Cross-Site Request Forgery attacks using Django's built-in `{% csrf_token %}` template tag



## Test Files

All automated tests are located in `webapp/tests.py`. To run them, execute the following command from the project root directory:

```
python manage.py test webapp
```

All 14 tests should pass.

### Test Summary

| Test Class | Type | What it Tests |
|---|---|---|
| `DogDonorModelTest` | Model | `DogDonor` field values and owner relationship |
| `LoginViewTest` | View | Page loads; valid login redirects |
| `DogOwnerRegoViewTest` | View | Page loads; invalid POST stays on form |
| `ApproveDonorDogsViewTest` | View | Redirects unauthenticated and wrong-role users |
| `DogOwnerRegistrationFormTest` | Form | Valid data; bad mobile; password mismatch |
| `BloodDonationRequestFormTest` | Form | Valid data; missing blood type; past date |

---

## Use of Generative AI

**Joel Maxwell** — Claude (Anthropic)
- **Used for:** Code generation, code explanation, debugging, and readme.md template creation.
- **Review process:** All generated code was reviewed, tested in the browser, and manually verified against the assignment specification before being committed

**Maximus Hunt** — Claude (Anthropic)
- **Used for:** Code generation, code explanation and debugging
- **Review process:** All generated code was reviewed, tested in the browser, and manually verified against the assignment specification before being committed

**Jazvir Dhadlie** —
- **Used for:**
- **Review process:**

**Dominic Fares** — Claude (Anthropic)
- **Used for:** Code generation, code explanation and debugging
- **Review process:** All generated code was reviewed, tested in the browser, and manually verified against the assignment specification before being committed


