pipeline {

    agent any

    parameters {

        choice(
            name: 'ACTION',
            choices: ['DEPLOY', 'ROLLBACK'],
            description: 'Select deployment or rollback'
        )

        choice(
            name: 'VERSION',
            choices: ['v1', 'v2', 'v3'],
            description: 'Select Python website version'
        )
    }

    stages {

        stage('GitHub Checkout') {

            when {
                expression {
                    params.ACTION == 'DEPLOY'
                }
            }

            steps {

                checkout scm
            }
        }

        stage('Docker Build') {

            when {
                expression {
                    params.ACTION == 'DEPLOY'
                }
            }

            steps {

                sh '''
                docker build -t docker-python:${VERSION} .
                '''
            }
        }

        stage('Deploy Python Website') {

            steps {

                sh '''
                docker image inspect docker-python:${VERSION}

                docker rm -f python-container || true

                docker run -d \
                --name python-container \
                -p 8091:5000 \
                docker-python:${VERSION}
                '''
            }
        }

        stage('Check Deployment') {

            steps {

                sh '''
                docker ps

                curl --retry 5 --retry-connrefused --fail http://localhost:8091
                '''
            }
        }
    }

    post {

        success {

            echo "Python ${params.VERSION} deployed successfully"
        }

        failure {

            echo "Python deployment failed"
        }
    }
}
