function validateEligibilityTest() {
    const dog = document.forms["viewEligibility"]["dog"];

    if (dog == "") {
        alert("Please select a dog");
        return false;
    }
}