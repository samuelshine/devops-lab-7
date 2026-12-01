pipeline {
  agent any
  triggers {
    pollSCM('* * * * *')   // check GitHub every minute
  }
  environment {
    IMAGE = 'pipeline-demo'
    APP_PORT = '8081'
  }
  stages {
    stage('Checkout') {
      steps {
        checkout scm
        sh 'git log -1 --oneline'
      }
    }
    stage('Install') {
      steps {
        dir('app') { sh 'node --version && npm ci' }
      }
    }
    stage('Test') {
      steps {
        dir('app') { sh 'npm test' }
      }
    }
    stage('Build Image') {
      steps {
        sh '''
          docker build -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest \
            --build-arg BUILD_NUMBER=$BUILD_NUMBER \
            --build-arg GIT_SHA=$GIT_COMMIT \
            --build-arg DEPLOYED_BY=Jenkins app
        '''
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          docker rm -f $IMAGE || true
          docker run -d --name $IMAGE -p $APP_PORT:3000 $IMAGE:$BUILD_NUMBER
          sleep 3
          docker exec $IMAGE wget -qO- http://localhost:3000/health
        '''
      }
    }
  }
  post {
    success { echo "Deployed build ${env.BUILD_NUMBER} on http://localhost:${env.APP_PORT}" }
    failure { echo 'Pipeline failed, nothing was deployed' }
  }
}
