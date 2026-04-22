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