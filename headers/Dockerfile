FROM node:18
WORKDIR /app

# Copy package.json and install dependencies
COPY package*.json ./
RUN npm install --omit=dev

# Copy the rest of the application code
COPY . .

# Expose port 3000
EXPOSE 3000

# Use node to run the server
CMD ["node", "server.js"]
