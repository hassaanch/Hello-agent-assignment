# 🚀 Packaged UV Application with Gemini API

This project demonstrates how to build and run a **packaged UV application** that integrates with the **Google Gemini API** using the `agents` library.

---

## 📦 Project Structure
```
packaged-app/
├── src/
│   └── packaged_app/
│       └── __init__.py
│       └── main.py
├── .env
├── pyproject.toml
└── README.md
```

---

## ⚙️ Prerequisites
Before running the app, make sure you have:

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) installed
- A valid **Google Gemini API key**

---

## 🔑 Environment Variables
Create a `.env` file in the root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

---

## 🛠️ Setup Instructions

### 1️⃣ Initialize the UV package
```bash
uv init --package packaged-app
```
![alt text](image.png)
---

### 2️⃣ Sync dependencies
```bash
uv sync
```
![alt text](image-1.png)


---

### 3️⃣ Run the app
```bash
uv run packaged-app
```
![alt text](image-2.png)
---

## 📜 Code Example (`main.py`)

```python
from agents import Agent, Runner, AsyncOpenAI, set_default_openai_api, set_tracing_disabled, OpenAIChatCompletionsModel
from dotenv import load_dotenv
import os

def main():
    load_dotenv()

    external_client = AsyncOpenAI(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=os.getenv("GEMINI_API_KEY")
    )

    set_default_openai_api(external_client)
    set_tracing_disabled(True)

    model = OpenAIChatCompletionsModel(
        model="gemini-2.5-flash",
        openai_client=external_client
    )

    agent = Agent(
        name="SimpleAgent",
        model=model,
        instructions="You are a concise assistant that greets the user in a single short sentence."
    )

    result = Runner.run_sync(agent, "Say hello in one short sentence.")
    print(result.final_output)

if __name__ == "__main__":
    main()
```

---

## ✅ Expected Output
When you run the app, you should see a **short greeting message** like:

```
Hello! Nice to meet you.
```

---

## 📄 License
This project is licensed under the MIT License.
