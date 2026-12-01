FROM node:22-bookworm-slim
WORKDIR /app
COPY --chown=node:node *.mjs package.json ./
COPY --chown=node:node public ./public
RUN mkdir -p /var/lib/kundari && chown node:node /var/lib/kundari && chmod 700 /var/lib/kundari
USER node
ENV NODE_ENV=production PORT=4173 KUNDARI_DATA_DIR=/var/lib/kundari
EXPOSE 4173
CMD ["node", "production564.mjs"]
