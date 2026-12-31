FROM python:3.15.2-slim

# Evitar archivos .pyc
ENV PYTHONDONTWRITEBYTECODE=1

# Mostrar logs inmediatamente
ENV PYTHONUNBUFFERED=1

# Evitar consultas de actualización de pip
ENV PIP_DISABLE_PIP_VERSION_CHECK=1

# Directorio de trabajo
WORKDIR /app

# Seleccionar archivo de dependencias
ARG REQUIREMENTS_FILE=requirements/production.txt

# Copiar e instalar dependencias
COPY requirements/ ./requirements/

RUN pip install --no-cache-dir -r ${REQUIREMENTS_FILE}

# Copiar código del proyecto
# COPY . .

RUN addgroup --system django \
    && adduser --system --ingroup django django

COPY --chown=django:django . .

USER django

EXPOSE 8000
