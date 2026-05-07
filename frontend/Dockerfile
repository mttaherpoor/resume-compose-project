FROM node:18-alpine

# RUN addgroup app && adduser -S -G app app
# USER app

WORKDIR /app

COPY package*.json ./

RUN echo "Trying default npm registry..." && \
    npm install || \
    (echo "Default failed, switching to mirror..." && \
     npm config set registry https://mirror-npm.runflare.com && \
     npm config set strict-ssl false && \
     npm install)

COPY . .

EXPOSE 3000

CMD ["npm", "start"]