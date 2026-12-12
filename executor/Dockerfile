FROM node:24-slim
WORKDIR /app/executor
COPY schemas /app/schemas
COPY executor/package.json executor/package-lock.json ./
RUN npm ci
COPY executor .
RUN npm run build && npm prune --omit=dev
EXPOSE 8080
CMD ["node", "dist/src/server.js"]
