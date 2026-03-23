document.getElementById("feedbackForm").addEventListener("submit", function(event) {

    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let mobile = document.getElementById("mobile").value;
    let department = document.getElementById("department").value;
    let feedback = document.getElementById("feedback").value;
    let gender = document.querySelector('input[name="gender"]:checked');

    let emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;

    if (name === "") {
        alert("Name cannot be empty");
        event.preventDefault();
        return;
    }

    if (!email.match(emailPattern)) {
        alert("Invalid Email");
        event.preventDefault();
        return;
    }

    if (isNaN(mobile) || mobile.length != 10) {
        alert("Invalid Mobile Number");
        event.preventDefault();
        return;
    }

    if (!gender) {
        alert("Select Gender");
        event.preventDefault();
        return;
    }

    if (department === "") {
        alert("Select Department");
        event.preventDefault();
        return;
    }

    if (feedback.split(" ").length < 10) {
        alert("Feedback must have at least 10 words");
        event.preventDefault();
        return;
    }

    alert("Form Submitted Successfully!");
});