# 🎓 Student Feedback Registration Form

A full-stack mini project that demonstrates form design, validation, automated testing using Selenium, and CI/CD integration using Jenkins Pipeline.

---

## 🚀 Project Overview

This project is a **Student Feedback Registration Form** built using:

* **HTML & CSS** → Form structure and UI design
* **JavaScript** → Client-side validation
* **Selenium (Python)** → Automated testing
* **Jenkins Pipeline** → Test automation and execution

The goal is to simulate a real-world workflow where a web form is created, validated, tested, and automated.

---

## ✨ Features

* User-friendly feedback form UI
* Input validation using JavaScript:

  * Name cannot be empty
  * Email must be valid
  * Mobile number must be 10 digits
  * Gender selection required
  * Department selection required
  * Feedback must be at least 10 words
* Automated testing using Selenium:

  * Form submission with valid data
  * Validation error checks
* Jenkins Pipeline integration:

  * Automated dependency installation
  * Automated test execution

---

## 🛠️ Technologies Used

* HTML5
* CSS3 (Modern UI styling)
* JavaScript (Validation)
* Python (Selenium)
* Jenkins (CI/CD Pipeline)

---

## 📁 Project Structure

```
student-feedback-form/
│
├── index.html        # Main form UI
├── style.css         # Styling (UI/UX)
├── script.js         # Form validation logic
├── test.py           # Selenium test script
└── README.md         # Project documentation
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/student-feedback-form.git
cd student-feedback-form
```

---

### 2️⃣ Install Dependencies

Make sure Python is installed, then run:

```
pip install selenium
pip install webdriver-manager
```

---

### 3️⃣ Run the Project

Open the form manually:

```
index.html
```

---

### 4️⃣ Run Selenium Test

```
python test.py
```

This will:

* Open the form
* Fill in details
* Submit automatically

---

## 🔁 Jenkins Pipeline Integration

The project includes a Jenkins Pipeline that automates testing.

### Pipeline Stages:

* **Setup** → Install dependencies
* **Test Execution** → Run Selenium script

### Sample Pipeline Script:

```groovy
pipeline {
    agent any

    stages {
        stage('Setup') {
            steps {
                bat '''
                "C:\\Program Files\\Python313\\python.exe" -m pip install selenium
                "C:\\Program Files\\Python313\\python.exe" -m pip install webdriver-manager
                '''
            }
        }

        stage('Run Test') {
            steps {
                bat '''
                "C:\\Program Files\\Python313\\python.exe" test.py
                '''
            }
        }
    }
}
```

---

## 🎯 Learning Outcomes

* Built responsive web forms using HTML & CSS
* Implemented client-side validation using JavaScript
* Learned Selenium for automated testing
* Understood CI/CD basics using Jenkins Pipeline

---

## 📌 Conclusion

This project demonstrates how frontend development, testing, and automation can be combined into a single workflow, reflecting real-world software development practices.

---

## 👩‍💻 Author

**Madhura Yawalkar**
B.Tech CSE Student



