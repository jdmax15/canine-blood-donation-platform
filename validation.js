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