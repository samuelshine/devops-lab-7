FROM jenkins/jenkins:lts-jdk21
USER root
# Docker CLI (talks to the host daemon through the mounted socket) and Node.js for tests
RUN apt-get update && apt-get install -y --no-install-recommends docker-cli nodejs npm curl \
    && rm -rf /var/lib/apt/lists/*
ENV JAVA_OPTS="-Djenkins.install.runSetupWizard=false"
RUN jenkins-plugin-cli --plugins workflow-aggregator git pipeline-stage-view
COPY init.groovy /usr/share/jenkins/ref/init.groovy.d/init.groovy
