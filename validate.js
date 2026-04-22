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

    if (value.length < 5 && (reason == "tempIneligible" || reason == "permIneligible")) {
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

    if (reason === "tempIneligible") {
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

function validateEligibilityAssessment() {
    validateDogSelector(document.getElementById('dog'), document.getElementById('dog-error'));
    validateStatusSelector(document.getElementById('eligibilityStatus'), document.getElementById('eligibilityStatus-error'));
    validateIneligibleReason(document.getElementById('ineligibleReason'), document.getElementById('ineligibleReason-error'));
    validateAssessmentDate(document.getElementById('assessmentDate'), document.getElementById('assessmentDate-error'));
    validateNextEligibleDate(document.getElementById('nextEligibleDate'), document.getElementById('nextEligibleDate-error'));
    validateStaffName(document.getElementById('staffName'), document.getElementById('staffName-error'));
    validateCheckBox(document.getElementById('eligibilityConfirmation'), document.getElementById('eligibilityConfirmation-error'));
    

    var spans = document.querySelectorAll('.error-msg');
    for (var i = 0; i < spans.length; i++) {
        if (spans[i].innerHTML !== "") {
            return false;
        }
    }
    return true;
}