# ChatBot (LangChain + Groq + Streamlit)

A simple Streamlit chatbot that uses a LangChain prompt pipeline with Groq LLM inference.

## Features

- Streamlit web UI for user questions
- LangChain prompt template with system + user messages
- Groq model integration (`llama-3.1-8b-instant`)
- Output parsing using `StrOutputParser`
- Optional LangSmith tracing support

## Project Structure

```text
.
├── app.py
├── requirements.txt
└── .env
```

## Requirements

- Python 3.9+
- A Groq API key

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key_optional
```

Notes:

- `GROQ_API_KEY` is required. The app stops with an error if it is missing.
- `LANGCHAIN_API_KEY` is optional and only needed when using LangSmith tracing.

## Run the App

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal (usually `http://localhost:8501`).

## Flowchart

```mermaid
flowchart TD
    A[User opens Streamlit app] --> B[Enter question in text input]
    B --> C{GROQ_API_KEY available?}
    C -- No --> D[Show error in UI and stop]
    C -- Yes --> E[Build LangChain chain]
    E --> F[Prompt template\nSystem + User question]
    F --> G[ChatGroq model\nllama-3.1-8b-instant]
    G --> H[StrOutputParser]
    H --> I[Display response in Streamlit]
```

## How It Works (Pipeline)

1. Load environment variables from `.env`.
2. Configure optional LangSmith tracing environment values.
3. Build a prompt template with:
   - System instruction: helpful assistant behavior
   - User message: `Question: {question}`
4. Read question from Streamlit input field.
5. Send question through chain: `prompt | llm | output_parser`.
6. Render model output in the Streamlit app.

## Troubleshooting

- Error: `GROQ_API_KEY is missing in .env`
  - Add `GROQ_API_KEY` to your `.env` file and restart the app.
- Blank output
  - Ensure you entered text in the input box.
- Dependency issues
  - Reinstall with: `pip install -r requirements.txt`

## License

Add your preferred license here.
