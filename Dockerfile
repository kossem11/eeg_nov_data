FROM python:3.9-slim

# Установка системных зависимостей для MNE-Python
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    python3-dev \
    git \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Установка Python пакетов
RUN pip install --no-cache-dir \
    mne==1.6.1 \
    pandas==2.0.3 \
    numpy==1.24.3 \
    scipy==1.10.1

# Создание структуры директорий
RUN mkdir -p /app/data/raw_data /app/data/preprocesed /app/readers /app/models

# Рабочая директория
WORKDIR /app

# Копирование исходного кода
COPY readers/ /app/readers/
COPY models/ /app/models/
COPY main.py /app/

# Точка монтирования для данных
VOLUME ["/app/data/raw_data", "/app/data/preprocesed"]

# Запускаем основной скрипт
CMD ["python", "main.py"]