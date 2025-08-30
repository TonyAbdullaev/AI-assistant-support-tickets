# 🤖 AI Homework Assistant

Этот проект представляет собой простого **чат-ассистента** на базе **Streamlit** и **Gemini API**, который:
- Отвечает на вопросы о компании TEMP.
- Если ответа нет в данных — извиняется с `"Sorry,"`.
- Автоматически создает тикет в GitHub (репозиторий для поддержки).

---

## 🚀 Функционал
- Чат-интерфейс на **Streamlit**.
- Ответы формируются через **Google Gemini API** (`gemini-1.5-flash`).
- При невозможности ответа создается **GitHub Issue** в указанном репозитории.

---

## 🛠 Установка и запуск

### 1. Клонируй репозиторий
```bash
git clone https://github.com/TonyAbdullaev/AI-assistant-support-tickets.git
cd AI-assistant-support-tickets
