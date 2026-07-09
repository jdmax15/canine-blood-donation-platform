# Dwight's Doggy Donors

A full-stack Django web application for managing a canine blood donation program, connecting dog owners, veterinary clinics, and program staff through role-based workflows: donor registration and approval, eligibility assessment, clinic blood requests, donor matching, and donation recording.

> This is a public mirror of a university group project (Western Sydney University, Software Engineering Fundamentals, Autumn 2026, graded High Distinction). Built by a 4-person Agile team; see [My Role](#my-role) below.

## Features

**Dog Owners** register accounts, enrol dogs into the donation program, track donation history and eligibility status, and receive notifications.

**Veterinary Clinics** submit routine or emergency blood donation requests, search eligible donors by blood type, and track request status. Owner personal details are never exposed to clinic users.

**Authorised Staff** approve or reject donor registrations, perform eligibility assessments, match eligible donors to clinic requests, and record completed donations. Individual staff permissions are enforced per action.

**Administrators** manage staff accounts, assign granular permissions, and define the eligibility policies that drive assessments.

## Tech Stack

- Python / Django (MVT architecture, Django ORM, template engine)
- SQLite (development database)
- HTML / CSS / JavaScript
- Django's built-in test framework (14 automated tests)
- Git / GitHub Projects with Agile/Scrum workflow

## Security Design

- All non-public views require authentication, with role-based access control enforced on every view via a custom `@role_required` decorator
- Granular staff permissions enforced through a `@staff_permission_required` decorator backed by a `StaffPermission` model
- Custom password policy: minimum 8 characters with uppercase, lowercase, digit, and special character requirements, hashed with Django's default PBKDF2
- Clinic-facing donor search returns dog and blood type information only, keeping owner contact details private
- CSRF protection on all POST forms

## Setup

```bash
git clone https://github.com/jdmax15/canine-blood-donation-platform.git
cd canine-blood-donation-platform
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser # create your own admin account
python manage.py runserver
```

Then open `http://127.0.0.1:8000/`. The `SECRET_KEY` is read from the `DJANGO_SECRET_KEY` environment variable, with a development fallback, so no configuration is needed to run locally. This is an academic project and is not configured for production deployment.

## Tests

```bash
python manage.py test webapp
```

14 tests covering models (field values and relationships), views (access control, redirects for unauthenticated and wrong-role users), and forms (validation of registration and blood request data).

## My Role

I served as Scrum Master and lead developer: I created the user stories, allocated tasks, and managed the backlog through GitHub Projects, ran sprint planning, standups, and retrospectives, and coordinated the team's branching and pull-request workflow. On the implementation side I personally built the majority of the application end-to-end, including the data models, views, templates, authentication, and the automated test suite.

Development was AI-assisted (Anthropic's Claude), with all generated code reviewed, tested in the browser, and verified against the project specification before being committed.

## Team

Built with Maximus Hunt, Jazvir Dhadlie, and Dominic Fares as PEN Group 4.
