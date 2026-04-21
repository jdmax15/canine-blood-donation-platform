function validateEligibilityAssessment() {
    const dog = document.forms["eligibilityAssessment"]["dog"].value;
    const status = document.forms["eligibilityAssessment"]["eligibilityStatus"].value;
    //const reason = document.forms["eligibilityAssessment"]["ineligibleReason"].value;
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

    if (date == "") {
        alert("Please input the correct date the dog was assessed on");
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
