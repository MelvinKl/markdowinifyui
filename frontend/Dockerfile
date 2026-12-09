FROM node:20-alpine AS build

WORKDIR /app

# npm ci (not npm install) so the image builds from exactly package-lock.json —
# same dependency set the CI test workflow installs (issue #4).
COPY package.json package-lock.json ./
RUN npm ci

COPY . .
# CRA bakes process.env.REACT_APP_* into the bundle at BUILD time. The
# k8s Deployment sets REACT_APP_API_URL=/api at runtime, but nginx serving a
# pre-built SPA can't apply it — it must be set during the build, otherwise
# the bundle falls back to http://localhost:8080 and the UI is broken.
ENV REACT_APP_API_URL=/api
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
