# app.py
from langchain import LangChain
import os
from flask import Flask, render_template, request
from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.tools import tool
from langchain import hub
from langchain.agents import create_agent as create_react_agent
from langchain.agents import AgentExecutor
from dotenv import load_dotenv
from markdown_it import MarkdownIt

# Load environment variables from .env file
load_dotenv()

# Initialize Flask App
app = Flask(__name__)

# Environment Variable Checks
groq_api_key = os.environ.get("GROQ_API_KEY")
serper_api_key = os.environ.get("SERPER_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set.")
if not serper_api_key:
    raise ValueError("SERPER_API_KEY environment variable not set.")

# Initialize LLM
try:
    # Using a model known for creative tasks, adjust if needed
    llm = ChatGroq(temperature=0.7, model_name="llama3-70b-8192")
except Exception as e:
    print(f"Error initializing Groq LLM: {e}")
    llm = None # Set llm to None or handle error

# Initialize Tools
try:
    search_wrapper = GoogleSerperAPIWrapper()
    search_tool = Tool(
        name="Internet Search",
        func=search_wrapper.run,
        description="Useful for when you need to find inspiration, fact-check details for a story, or research writing techniques or genre conventions."
    )
    tools = [search_tool]
except Exception as e:
    print(f"Error initializing Search Tool: {e}")
    tools = [] # Set tools to empty or handle error

# Agent Role Definition (Creative Writing Assistant)
agent_role_writing = "[FILL IT]"
goal_writing = "[FILL IT]"
backstory_writing = """
                        [FILL IT!]
                    """
system_message_writing = f"Role: {agent_role_writing}\nGoal: {goal_writing}\nBackstory: {backstory_writing}"

# Flask Routes
@app.route('/')
def index():
    """Renders the main input form page."""
    return render_template('index.html')

@app.route('/run_agent', methods=['POST'])
def run_agent():
    """Handles form submission, runs the writing agent, and displays results."""
    if not llm or not tools:
         return "Error: LLM or Tools not initialized properly.", 500

    # Get form data for writing assistant
    genre = request.form.get('genre')
    style = request.form.get('style') # Optional
    prompt_text = request.form.get('prompt')

    if not genre or not prompt_text:
        return "Genre and Prompt are required fields.", 400

    # Construct the task description for the agent
    task_description = f"User request for creative writing assistance:\n"
    task_description += f"- Genre: {genre}\n"
    if style:
        task_description += f"- Desired Style: {style}\n"
    task_description += f"- Specific Request: {prompt_text}\n"

    try:
        # Get the ReAct prompt template
        prompt_template_hub = hub.pull("hwchase17/react")

        # Add the specific role system message to the base prompt
        full_prompt_text = system_message_writing + "\n\n" + prompt_template_hub.template
        custom_prompt_template = type(prompt_template_hub)(template=full_prompt_text, input_variables=prompt_template_hub.input_variables)

        # Create the ReAct agent
        agent = create_react_agent(llm, tools, custom_prompt_template)

        # Create the Agent Executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=True, # Set to False in production if desired
            handle_parsing_errors=True,
            max_iterations=10
        )

        # Run the agent with the constructed task description
        result = agent_executor.invoke({"input": task_description})

        # Render Markdown result to HTML
        md = MarkdownIt()
        raw_output = result.get('output', 'Agent did not return a final answer.')
        if not isinstance(raw_output, str):
            raw_output = str(raw_output)

        html_result = md.render(raw_output)

    except Exception as e:
        print(f"Error during agent execution: {e}")
        html_result = f"<p><strong>An error occurred while processing your request:</strong></p><pre>{str(e)}</pre>"

    return render_template('results.html', result=html_result)

# Run the App
if __name__ == '_main_':
    # Use debug=False for production
    # Use host='0.0.0.0' to make it accessible on your network
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))