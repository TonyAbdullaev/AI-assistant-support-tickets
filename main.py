import os
import streamlit as st
import requests
import google.generativeai as genai

# api_key = os.environ.get("GEMINI_API_KEY")
# api_key = "твой_gemini_api_key"

genai.configure(api_key=api_key)

model = genai.GenerativeModel(
    model_name='gemini-1.5-flash',
    system_instruction=(
        "You are an assistant of TEMP company. "
        "If the question is not about the company or the answer is not in the dataset below, respond with 'Sorry, ' at the beginning. "
        "Use this data to respond. "
        "Working hours: 8:00 - 20:00. "
        "Location: NYC, USA. "
        "Phone number: +1 000 000 000. "
        "Email: info@company.com"
    )
)

# github_api = os.environ.get("GITHUB_TOKEN")
# github_api = "твой_github_token"


def github_ticket(name, repo, title, body, gh_api):
    url = f"https://api.github.com/repos/{name}/{repo}/issues"
    headers = {
        "Authorization": f"token {gh_api}",
        "Accept": "application/vnd.github+json"
    }
    data = {"title": title, "body": body}

    try:
        response = requests.post(url, json=data, headers=headers, timeout=10)
        response.raise_for_status()
        if response.status_code == 201:
            return response.json()
        else:
            st.error(f"GitHub API returned unexpected status: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Error creating GitHub ticket: {e}")
        return None


st.title("AI Homework")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Write your question here"):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    cleanPrompt = prompt
    try:
        prompt = model.generate_content(prompt)
        response = prompt.text if prompt and hasattr(prompt, "text") else "Sorry, an error occurred."
    except Exception as e:
        response = f"Sorry, Gemini API error: {e}"

    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

    if response.startswith("Sorry,"):
        github_ticket(
            name="TonyAbdullaev",  # ник в GitHub
            repo="AI-assistant-support-tickets",  # название репозитория
            title="Didn't find the answer",
            body=cleanPrompt,
            gh_api=github_api
        )
