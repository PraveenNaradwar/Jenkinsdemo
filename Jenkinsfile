

pipeline{
    agent any
    stages{
        stage('checkout code'){
            steps{
                checkout scm
            }
        }
        stage('Run extract.py'){
            steps{
                bat "python extract.py"
            }
        }
    }
}