FROM debian:forky-slim

# Prep
RUN export DEBIAN_FRONTEND=noninteractive \
   && apt-get -y update \
   && apt-get -y install --no-install-recommends eatmydata

# zensical
RUN export DEBIAN_FRONTEND=noninteractive \
   && eatmydata apt-get -y install --no-install-recommends python3-venv \
   && eatmydata python3 -m venv .venv \
   && eatmydata .venv/bin/pip install zensical

# Linting and link checks
RUN export DEBIAN_FRONTEND=noninteractive \
   && eatmydata apt-get -y install --no-install-recommends codespell linkchecker make markdownlint netcat-openbsd \
   && eatmydata apt-get -y install --no-install-recommends mypy python3-jinja2

# Deployment
RUN export DEBIAN_FRONTEND=noninteractive \
   && eatmydata apt-get -y install --no-install-recommends openssh-client rsync

# Cleanup
RUN export DEBIAN_FRONTEND=noninteractive \
   && eatmydata apt-get clean \
   && rm -rf /var/lib/apt/lists/ /usr/share/doc/

