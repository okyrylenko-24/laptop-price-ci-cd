pipeline {
    agent any

    environment {
        TAG = "${env.BRANCH_NAME}-${env.BUILD_NUMBER}"
    }

    stages {
        stage('Build') {
            steps {
                sh 'docker build --progress=plain -t laptop-price:$TAG .'
            }
        }

        stage('Tests') {
            steps {
                sh 'docker run --rm laptop-price:$TAG python -m pytest -v'
            }
        }
    }
}