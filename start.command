#!/bin/bash

# Переходим в директорию, где находится этот скрипт
cd "$(dirname "$0")"

echo "🍌 Запуск Nano Banana Local..."
echo "-----------------------------------"

# Активируем виртуальное окружение
source venv/bin/activate

# Запускаем приложение
python app.py
