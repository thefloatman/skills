# Image for evals/run.py (QDR002). Logins come in at `docker run` (-e NAME), never here.
FROM node:22-bookworm-slim
RUN apt-get update \
 && apt-get install -y --no-install-recommends git python3 ca-certificates \
 && rm -rf /var/lib/apt/lists/*
RUN npm install -g @anthropic-ai/claude-code@2.1.332 @opencode/cli@2.4.5
# Non-root: Claude Code refuses --dangerously-skip-permissions as root.
USER node
WORKDIR /home/node
RUN git config --global user.name eval && git config --global user.email eval@example.invalid \
 && echo '{"hasCompletedOnboarding": true}' > /home/node/.claude.json
