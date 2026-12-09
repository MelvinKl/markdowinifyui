FROM node:20-alpine AS build

WORKDIR /app

# npm ci (not npm install) so the image builds from exactly package-lock.json —
# same dependency set the CI test workflow installs (issue #4).
COPY package.json package-lock.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
