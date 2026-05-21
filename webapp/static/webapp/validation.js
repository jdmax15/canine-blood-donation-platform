function clearError(element, errorSpanId) {
    var span = document.getElementById(errorSpanId);
    if (span) span.innerHTML = '';
    element.style.border = '1px solid #ccc';
}

function validateRequired(element, errorSpan, fieldName) {
    var value = element.value.trim();
    if (value.length === 0) {
        errorSpan.innerHTML = fieldName + " is required.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validatePostcode(element, errorSpan) {
    var value = element.value.trim();
    var regExp = /^\d{4}$/;
    if (value.length === 0) {
        errorSpan.innerHTML = "Postcode is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = "Postcode must be exactly 4 digits.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateContact(element, errorSpan) {
    var value = element.value.trim();
    var phoneRegExp = /^0[0-9]{9}$/;
    var emailRegExp = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
    if (value.length === 0) {
        errorSpan.innerHTML = "Contact details are required.";
        element.style.border = "1px solid #ff0000";
    } else if (!phoneRegExp.test(value) && !emailRegExp.test(value)) {
        errorSpan.innerHTML = "Enter a valid Australian phone number (e.g. 0298765432) or email address.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateEmail(element, errorSpan) {
    var value = element.value.trim();
    var regExp = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
    if (value.length === 0) {
        errorSpan.innerHTML = "Email address is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = "Invalid email address.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateName(element, errorSpan, fieldName, minLength, maxLength) {
    var value = element.value.trim();
    var regExp = /^[a-zA-Z]+$/;
    if (value.length === 0) {
        errorSpan.innerHTML = fieldName + " is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = fieldName + " must contain letters only.";
        element.style.border = "1px solid #ff0000";
    } else if (value.length < minLength || value.length > maxLength) {
        errorSpan.innerHTML = fieldName + " must be between " + minLength + " and " + maxLength + " chars.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateFullName(element, errorSpan, fieldName, minLength, maxLength) {
    var value = element.value.trim();
    var regExp = /^[a-zA-Z]+( [a-zA-Z]+)*$/;
    if (value.length === 0) {
        errorSpan.innerHTML = fieldName + " is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = fieldName + " must contain letters only and a first and last name.";
        element.style.border = "1px solid #ff0000";
    } else if (value.length < minLength || value.length > maxLength) {
        errorSpan.innerHTML = fieldName + " must be between " + minLength + " and " + maxLength + " chars.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateBreedName(element, errorSpan, fieldName, minLength, maxLength) {
    var value = element.value.trim();
    var regExp = /^[a-zA-Z]+( [a-zA-Z]+)*$/
        if (value.length === 0) {
        errorSpan.innerHTML = fieldName + " is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = fieldName + " must contain letters and spaces only.";
        element.style.border = "1px solid #ff0000";
    } else if (value.length < minLength || value.length > maxLength) {
        errorSpan.innerHTML = fieldName + " must be between " + minLength + " and " + maxLength + " chars.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateNumberRange(element, errorSpan, fieldName, min, max) {
    var value = element.value.trim();
    if (value.length === 0) {
        errorSpan.innerHTML = fieldName + " is required.";
        element.style.border = "1px solid #ff0000";
    } else if (isNaN(value)) {
        errorSpan.innerHTML = fieldName + " must be a number only.";
        element.style.border = "1px solid #ff0000";
    } else if (value > max || value < min) {
        errorSpan.innerHTML = fieldName + " must be between " + min + " and " + max + ".";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }

}

function validateMobile(element, errorSpan) {
    var value = element.value.trim();
    var regExp = /^04\d{8}$/
    if (value.length === 0) {
        errorSpan.innerHTML = "A Mobile number is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = "Must start with 04 and be 10 digits. (0400467101)";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateAddress(element, errorSpan) {
    var value = element.value.trim();
    var regExp = /\b\d{4}$/
    if (value.length === 0) {
        errorSpan.innerHTML = "An address is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = "Must end with a 4 digit postcode.";
        element.style.border = "1px solid #ff0000";
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validatePassword(element, errorSpan) {
    var value = element.value;
    var uppercaseRegExp = /[A-Z]/
    var lowercaseRegExp = /[a-z]/
    var numberRegExp = /[0-9]/
    var specCharRegExp = /[^a-zA-Z0-9]/
    if (value.length === 0) {
        errorSpan.innerHTML = "A password is required.";
        element.style.border = "1px solid #ff0000";
    } else if (value.length < 8) {
        errorSpan.innerHTML = "Password must be at least 8 characters long.";
        element.style.border = "1px solid #ff0000";
    } 
    else if (!uppercaseRegExp.test(value)) {
        errorSpan.innerHTML = "Password must contain at least 1 uppercase letter.";
        element.style.border = "1px solid #ff0000";
    } else if (!lowercaseRegExp.test(value)) {
        errorSpan.innerHTML = "Password must contain at least 1 lowercase letter.";
        element.style.border = "1px solid #ff0000";   
    } else if (!numberRegExp.test(value)) {
        errorSpan.innerHTML = "Password must contain at least 1 number.";
        element.style.border = "1px solid #ff0000";
    } else if (!specCharRegExp.test(value)) {
        errorSpan.innerHTML = "Password must contain at least 1 special character.";
        element.style.border = "1px solid #ff0000";   
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateConfirmPassword(element, errorSpan) {
    var passwordValue = document.getElementById('password').value;
    var confirmPasswordValue = element.value;
    if (confirmPasswordValue.length === 0) {
        errorSpan.innerHTML = "Please confirm password from above.";
        element.style.border = "1px solid #ff0000";   
    }
    else if (passwordValue !== confirmPasswordValue) {
        errorSpan.innerHTML = "Passwords must match.";
        element.style.border = "1px solid #ff0000";   
    } else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateDogSelector(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "You have not selected a dog.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateDogSearch(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "You have not selected a dog.";
        element.style.border = "1px solid #ff0000";
    }
    else if (!Object.keys(dogData).includes(value)) {
        errorSpan.innerHTML = "Please select a dog from the list.";
    }
}

function validateClinicSelector(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "You have not selected a registered clinic.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateDogBloodType(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "You have not selected a blood type.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}  

function validateDonationRequest(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "You have not selected a donation request.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}  

function validateStatusSelector(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "You have not selected a status for the dog.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateIneligibleReason(element, errorSpan) {
    var value = element.value;
    var reason = document.getElementById("eligibilityStatus").value;

    if (value.length < 5 && (reason == "temp_ineligible" || reason == "perm_ineligible")) {
        errorSpan.innerHTML = "Please provide a reason (minimum 5 characters).";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }  

}

function validateAssessmentDate(element, errorSpan) {
    var value = element.value;

    if (value === "") {
        errorSpan.innerHTML = "Please enter the assessment date.";
        element.style.border = "1px solid #ff0000";
    }

    else if (new Date(value) > new Date()) {
        errorSpan.innerHTML = "Assessment date must be today or in the past";
        element.style.border = "1px solid #ff0000";      
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }

}

function validateNextEligibleDate(element, errorSpan) {
    var value = element.value;
    var reason = document.getElementById("eligibilityStatus").value;

    if (reason === "temp_ineligible") {
        if (value === "") {
            errorSpan.innerHTML = "Please enter the next eligible date.";
            element.style.border = "1px solid #ff0000";
        }

        else if (new Date(value) <= new Date()) {
            errorSpan.innerHTML = "Next eligible date must be a future date.";
            element.style.border = "1px solid #ff0000";
        }

        else {
            errorSpan.innerHTML = "";
            element.style.border = "1px solid #ccc";
        }
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }

}

function validateStaffName(element, errorSpan) {
    var value = element.value.trim();

    if (value === "") {
        errorSpan.innerHTML = "A staff name is required.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }

    
}

function validateCheckBox(element, errorSpan) {
    var value = element.checked;

    if (value === false) {
        errorSpan.innerHTML = "Please tick the confirmation box";
        element.style.border = "1px solid #ff0000";      
    }

    else {
        errorSpan.innerHTML = "";
        element.style.border = "";
    }        
    
}

function validateRecoveryDate(element, errorSpan) {
    var value = element.value;
    var donationDate = document.getElementById("donationDate").value;

    if (value === "") {
        errorSpan.innerHTML = "Recovery date is required.";
        element.style.border = "1px solid #ff0000";
    }
    else if (new Date(value) <= new Date()) {
        errorSpan.innerHTML = "Recovery date must be in the future.";
        element.style.border = "1px solid #ff0000";
    }
    else if (donationDate && new Date(value) <= new Date(donationDate)) {
        errorSpan.innerHTML = "Recovery date must be after donation date.";
        element.style.border = "1px solid #ff0000";
    }
    else {
        errorSpan.innerHTML = "";
        element.style.border = "1px solid #ccc";
    }
}

function validateAdditionalNotes(element, errorSpan){
    var value = element.value;

    if (value.length > 500) {
        errorSpan.innerHTML = "Additional notes must contain less than 500 characters.";
        element.style.border = "1px solid #ff0000";
    }

    else {
        errorSpan.innerHTML = "";
        element.style.border = "";
    }
}


