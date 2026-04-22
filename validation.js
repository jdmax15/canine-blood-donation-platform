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

function validateName(element, errorSpan, fieldName) {
    var value = element.value.trim();
    var regExp = /^[a-zA-Z]+$/
    if (value.length === 0) {
        errorSpan.innerHTML = fieldName + " is required.";
        element.style.border = "1px solid #ff0000";
    } else if (!regExp.test(value)) {
        errorSpan.innerHTML = fieldName + " must contain letters only.";
        element.style.border = "1px solid #ff0000";
    } else if (value.length < 2 || value.length > 50) {
        errorSpan.innerHTML = fieldName + " must be between 2 and 50 chars.";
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