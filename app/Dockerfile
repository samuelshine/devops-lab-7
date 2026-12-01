FROM node:22-alpine
LABEL org.opencontainers.image.source="https://github.com/samuelshine/devops-lab-7"
ARG APP_VERSION=1.0.0
ARG BUILD_NUMBER=local
ARG GIT_SHA=unknown
ARG DEPLOYED_BY=manual
ENV APP_VERSION=$APP_VERSION BUILD_NUMBER=$BUILD_NUMBER GIT_SHA=$GIT_SHA DEPLOYED_BY=$DEPLOYED_BY PORT=3000
WORKDIR /app
COPY package.json server.js ./
USER node
EXPOSE 3000
CMD ["node", "server.js"]
