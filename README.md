# Nano Banana Local 🍌 | CYBERPUNK EDITION

Быстрый, стильный и легкий интерфейс для генерации изображений через локальный шлюз **Antigravity** (Gemini 3 Pro Image) с киберпанк-дизайном.

![Nano Banana Local Preview](https://img.shields.io/badge/UI-Gradio-blue) ![Theme-Cyberpunk](https://img.shields.io/badge/Theme-Cyberpunk-magenta)

🔗 **GitHub репозиторий:** [afilaga/nano_banana_local_antigravity](https://github.com/afilaga/nano_banana_local_antigravity)

## ⚡️ Требования

Для работы интерфейса вам необходим запущенный локальный API-шлюз **Antigravity Tools**. 
👉 **Скачать Antigravity Tools:** [lbjlaq/Antigravity-Manager](https://github.com/lbjlaq/Antigravity-Manager)

Убедитесь, что сервер Antigravity запущен на порту `8080` (это порт по умолчанию в нашем приложении). Если вы используете другой порт, измените его в `app.py` или `index.html`.

## 🚀 Как запустить

### Самый простой способ (для macOS):
Просто дважды кликните по скрипту **`start.command`** в папке проекта.
Он сам откроет терминал, включит виртуальное окружение и запустит приложение.
Интерфейс откроется в браузере по ссылке: `http://127.0.0.1:7860`

### Альтернативный запуск (HTML версия):
Если вы не хотите запускать Python, вы можете просто открыть файл **`index.html`** в любом браузере двойным кликом. Он работает напрямую с локальным шлюзом Antigravity!

---

## 🛠 Ручная установка и запуск через терминал

### 1. Клонирование и Установка
Откройте терминал:
```bash
git clone https://github.com/afilaga/nano_banana_local_antigravity.git
cd nano_banana_local_antigravity
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Запуск
```bash
source venv/bin/activate
python app.py
```

---

## 🤖 Agents
Проект использует локальную агентурную архитектуру через шлюз. Код спроектирован так, чтобы каждая функция (`generation_node`, `save_image_node`) в будущем могла выступать в качестве независимой Ноды (Node) в графовом редакторе.

Текущая реализация отправляет API-запросы к локальному серверу, не требуя реальных ключей OpenAI (используется плейсхолдер `sk-antigravity`). **Никакие ваши личные API-ключи нигде не сохраняются и не передаются в интернет!**

---

## 📂 Структура проекта
- `start.command`: Скрипт быстрого запуска (macOS).
- `app.py`: Основной код приложения на Python (Gradio UI).
- `index.html`: Полностью автономная веб-версия интерфейса, работающая без Python.
- `generated_images/`: Папка, куда автоматически сохраняются все генерации из Gradio-версии.
- `requirements.txt`: Список зависимостей Python.

---

> Created by [Andrey Filatiev](https://it.filatiev.pro)
