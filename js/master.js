function validateEligibilityAssessment() {
    const dog = document.forms["eligibilityAssessment"]["dog"].value;
    const status = document.forms["eligibilityAssessment"]["eligibilityStatus"].value;
    const reason = document.forms["eligibilityAssessment"]["ineligibleReason"].value;
    const date = document.forms["eligibilityAssessment"]["assessmentDate"].value;
    const nextDate = document.forms["eligibilityAssessment"]["nextEligibleDate"].value;
    const assesed = document.forms["eligibilityAssessment"]["staffName"].value;
    const check = document.forms["eligibilityAssessment"]["eligibilityConfirmation"].checked;

    if (dog == "") {
        alert("Please select a dog");
        return false;
    }

    if (status == "") {
        alert("Please Select Eligibility Status");
        return false;
    }

    if (status == "tempIneligible") {
        if (nextDate == "") {
            alert("Please enter the next eligible date for this current dog that's temporarily ineligible");
            return false;
        }
    }

    if (reason.length < 5 && (status == "tempIneligible" || status == "permIneligible")) {
        alert("Please put in a reason (5 characters above) if the dog is put as 'Temporarily Ineligible' or 'Permanently Ineligible'");
        return false;
    }

    if (date == "") {
        alert("Please input the correct date the dog was assessed on");
        return false;
    }

    if (new Date(date) > new Date()) {
        alert("Please select the proper assessment date (can be today or a previous date)");
        return false;
    }

    if (new Date(nextDate) <= new Date()) {
        alert("Next eligble date must be in the future");
        return false;
    }

    if (nextDate == "") {
        alert("Please input the correct date the dog will be eligible");
        return false;
    }

    if (assesed == "") {
        alert("Please input your name");
        return false;
    }

    if (check == false) {
        alert("Please tick the box");
        return false;
    }

}