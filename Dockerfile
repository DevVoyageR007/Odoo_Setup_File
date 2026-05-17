# ============================================================
# Odoo 19 - Smart Distribution ERP
# Docker image for production-like local deployment
# ============================================================

FROM python:3.12-slim AS base

# System dependencies required by Odoo and Python packages
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libjpeg-dev \
    libfreetype6-dev \
    libpng-dev \
    libcairo2-dev \
    libffi-dev \
    libmagic1 \
    git \
    curl \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install wkhtmltopdf for PDF report generation (not available in Debian Trixie repos)
RUN apt-get update && apt-get install -y --no-install-recommends \
    xfonts-base \
    xfonts-75dpi \
    fontconfig \
    libjpeg62-turbo \
    libx11-6 \
    libxext6 \
    libxrender1 \
    zlib1g \
    && curl -sL https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.bookworm_amd64.deb -o /tmp/wkhtmltopdf.deb \
    && dpkg -i /tmp/wkhtmltopdf.deb \
    && rm -f /tmp/wkhtmltopdf.deb \
    && apt-get install -y --no-install-recommends \
    fonts-noto-core \
    fonts-noto-cjk \
    fonts-dejavu-core \
    fonts-liberation \
    && fc-cache -f \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/odoo

# Install Python dependencies first (layer caching)
COPY requirements.txt .
COPY additional_requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir -r additional_requirements.txt

# Copy application source
COPY odoo/ ./odoo/
COPY addons/ ./addons/
COPY odoo-bin .
RUN chmod +x odoo-bin

# Copy addon directories
COPY custom_addons/ ./custom_addons/
COPY oca_addons/ ./oca_addons/
COPY marketplace_addons/ ./marketplace_addons/

# Create non-root user for security
RUN useradd -m -r -s /bin/bash odoo \
    && mkdir -p /var/lib/odoo \
    && chown -R odoo:odoo /opt/odoo /var/lib/odoo

USER odoo

EXPOSE 8019

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:8019/web/health || exit 1

ENTRYPOINT ["python3", "odoo-bin"]
CMD ["-c", "/etc/odoo/odoo.conf"]
