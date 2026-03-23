pipeline {
    agent any

    stages {

        stage('Setup') {
            steps {
                bat '''
                cd C:\\Users\\madhu\\OneDrive\\Desktop\\student-reg
                "C:\\Program Files\\Python313\\python.exe" -m pip install selenium
                "C:\\Program Files\\Python313\\python.exe" -m pip install webdriver-manager
                '''
            }
        }

        stage('Run Test') {
            steps {
                bat '''
                cd C:\\Users\\madhu\\OneDrive\\Desktop\\student-reg
                "C:\\Program Files\\Python313\\python.exe" test.py
                '''
            }
        }

    }
}