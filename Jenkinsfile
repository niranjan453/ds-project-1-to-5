pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code from Git'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Building the application'
                sh 'echo Build step running...'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated tests'
                sh 'echo Test step running...'
            }
        }

        stage('Package') {
            steps {
                echo 'Packaging build artifact'
                sh 'echo Packaging complete'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully.'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}