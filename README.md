# GenAI Deal Intelligence Engine (Free Tier Version)

This is the Proof of Concept (POC) implementation using **Free APIs**.

## Tech Stack
* **LLM**: Llama 3 (via Groq API) - Free tier available.
* **Embeddings**: HuggingFace `all-MiniLM-L6-v2` (Runs locally).
* **Vector DB**: FAISS.
* **Frontend**: Streamlit.

## Setup
1.  **Get a Free Groq API Key**:
    * Go to [console.groq.com](https://console.groq.com).
    * Login and create a new API Key.

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**:
    ```bash
    streamlit run app.py
    ```

4.  **Usage**:
    * Paste your Groq API Key in the sidebar.
    * Upload a Pitch Deck (PDF) or enter a website URL.
    * Click **Initialize Engine & Analyze**.
