# DevOps Lab 7: CI/CD with Jenkins and GitHub Actions

Samuel Shine (2547149), MCA, Christ University

`pipeline-demo` is a tiny Node.js app with two tests. The same repo is built and deployed by two CI/CD tools.

| Tool | Stages | Deploys to |
|---|---|---|
| Jenkins (in Docker) | Checkout, Install, Test, Build Image, Deploy | container on `localhost:8081` |
| GitHub Actions | build job (install, test, build image), deploy job (push, smoke test) | `ghcr.io/samuelshine/pipeline-demo` |

## Layout

```
app/                         Node.js app, tests, Dockerfile
Jenkinsfile                  declarative Jenkins pipeline
jenkins/                     Jenkins image (Docker CLI, Node, plugins) and init script
.github/workflows/ci-cd.yml  GitHub Actions workflow
scripts/                     screenshot renderer and doc builder
screenshots/                 one image per documented step
```

## Run Jenkins

```
docker build -t lab7-jenkins jenkins
docker run -d --name jenkins -u root -p 8080:8080 \
  -v /var/run/docker.sock:/var/run/docker.sock -v jenkins_home:/var/jenkins_home lab7-jenkins
```

Open http://localhost:8080, run `pipeline-demo`, then visit http://localhost:8081.
Security is switched off in `init.groovy` because this is a local lab setup.
