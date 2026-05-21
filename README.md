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
- `/dog-owner-rego/` — Register a new dog owner account
- `/vet-clinic-rego/` — Register a new veterinary clinic account

**Dog Owner**
- `/owner-profile/` — Update contact details and password
- `/dog-donor-rego/` — Enrol a dog into the blood donation program
- `/view-eligibility/` — View donation history, eligibility status, and next eligible date

**Veterinary Clinic**
- `/blood-donation-request/` — Submit a routine or emergency blood donation request

**Authorised Staff**
- `/eligibility-assessment/` — Assess and record a donor dog's eligibility
- `/donor-clinic-matching/` — Match eligible donors to blood donation requests
- `/record-blood-donation/` — Record the outcome of a completed blood donation

**Administrator**
- `/manage-staff/` — Create staff and admin accounts
- `/assign-permissions/<id>/` — Assign permissions to staff members

---

## User Credentials

| Name             | Email                       | Password  | Role               |
|------------------|-----------------------------|-----------|--------------------|
| admin            | admin@dog.com               | admin     | Superuser          |
| Dwight Schrute   | dwightschrute@gmail.com     | Par6Oho!  | Administrator      |
| West Sydney Vet  | wsv@gmail.com               | Par6Oho!  | Veterinary Clinic  |
| Sydney Vet       | sydneyvet@gmail.com         | Par6Oho!  | Veterinary Clinic  |
| John Smith       | johnsmith@gmail.com         | Par6Oho!  | Authorised Staff   |
| Joel Maxwell     | joel.maxwell15@gmail.com    | Par6Oho!  | Dog Owner          |

---

## Test Files

### Test File Locations

### How to Run Tests

---

## Use of Generative AI

**Joel Maxwell** — Claude (Anthropic)
- **Used for:** Code generation, code explanation, debugging, and readme.md formatting.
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


