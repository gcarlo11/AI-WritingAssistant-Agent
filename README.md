# AI Creative Writing Assistant - Flask App 

This Flask application provides a web interface to interact with an AI Creative Writing Assistant powered by Groq's Llama 3 LLM and LangChain. The assistant can help brainstorm ideas, develop plots, improve style, and more, using internet search capabilities when needed.

---

## Prerequisites

Before you begin, ensure you have the following installed:

* **Python:** Version 3.8 or higher. [Download Python](https://www.python.org/downloads/)
* **pip:** Python's package installer (usually comes with Python).

---

## Setup Instructions

Follow these steps to set up and run the application locally:

1. **Get the Code:**

   * If you cloned a repository: `git clone <repository_url>`
   * Or, ensure you have all the project files (`app.py`, `requirements.txt`, `.gitignore`, `templates/`, `static/`) in a single project directory.
2. **Navigate to Project Directory:**
   Open your terminal or command prompt and change to the project's root directory.

   ```bash
   cd path/to/your/project/directory
   ```
3. **Create a Virtual Environment:**
   It's highly recommended to use a virtual environment to manage dependencies.

   ```bash
   python -m venv venv
   ```

   This command creates a `venv` folder within your project directory.
4. **Activate the Virtual Environment:**

   * **On Windows (Command Prompt/PowerShell):**
     ```bash
     .\venv\Scripts\activate
     ```
   * **On macOS/Linux (Bash/Zsh):**
     ```bash
     source venv/bin/activate
     ```

   You should see `(venv)` prefixed to your terminal prompt, indicating the environment is active.
5. **Install Dependencies:**
   Install all the required Python packages listed in `requirements.txt`.

   ```bash
   pip install -r requirements.txt
   ```
6. **Set Up Environment Variables (`.env` file):**

   * Create a new file named `.env` in the root of your project directory (the same level as `app.py`).
   * Add your API keys to this file. **Replace the placeholder text** with your actual keys.
     ```dotenv
     # .env
     GROQ_API_KEY=your_groq_api_key_here
     SERPER_API_KEY=your_serper_api_key_here
     ```
   * **Get Keys:**
     * `GROQ_API_KEY`: Obtain from the GroqCloud console ([https://console.groq.com/](https://console.groq.com/)).
     * `SERPER_API_KEY`: Obtain from Serper ([https://serper.dev/](https://serper.dev/)).

---

## Running the Application

1. **Start the Flask Server:**
   Make sure your virtual environment (`venv`) is still active. Then run:

   ```bash
   python app.py
   ```

   Or

   ```bash
   flask run
   ```
2. **Access the Web Interface:**
   Open your web browser and navigate to the address shown in the terminal. It will typically be:
   `http://127.0.0.1:5000`
   Or, if you used `host='0.0.0.0'`, it might show an address like `http://0.0.0.0:5000` which you can access via `http://localhost:5000` or your machine's local IP address if accessing from another device on the same network.
3. **Use the Assistant:**

   * Fill in the **Genre**, **Desired Writing Style** (optional), and your **Request**.
   * Click "Generate Content".
   * Wait for the loading indicator to finish, and the results will be displayed.

---

## Stopping the Application

Press `Ctrl + C` in the terminal where the Flask server is running.

---

## Deactivating the Virtual Environment

When you are finished working on the project, you can deactivate the virtual environment:

```bash
deactivate
```

---

## Project File Structure

```
your_project_directory/
├── .env                  # Stores API keys (DO NOT COMMIT TO GIT)
├── .gitignore            # Specifies intentionally untracked files that Git should ignore
├── app.py                # Main Flask application logic
├── requirements.txt      # List of Python dependencies
├── static/               # Folder for CSS, JS, images
│   └── style.css         # Stylesheet for the web interface
├── templates/            # Folder for HTML templates
│   ├── index.html        # Main input form page
│   └── results.html      # Page to display agent results
└── venv/                 # Virtual environment folder (created by setup)
```
