FROM node:18
WORKDIR /app

# Copy package.json and install dependencies
COPY package*.json ./
RUN npm install express nodemon

# Copy the rest of the application code
COPY . .

# Use nodemon to run the server
CMD ["npx", "nodemon", "server.js"]