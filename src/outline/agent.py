# Importing basic libraries

from google.adk.agents import Agent, SequentialAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.tools import google_search, AgentTool, set_model_response_tool
from src.config.retry_config import retry_config
from src.outline.schema import OutlineSchema

# Creates outline for the blog, based on the user input
outline_agent = Agent(
    name="outline_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config,
        temperature = 0.3,
    ),
    description="Outline agent, creates outline for the blog",
    instruction=""" 
    Generate a blog outline as JSON that conforms EXACTLY to this schema:
    
    - title (string, <= 120 characters)
    - sections (3-7 items)
        - id
        - heading
        - goal
        - target_words (80-300)
    - estimated_total_words = sum of target_words
    
    Do not include any extra fields.
    Do not include prose outside JSON.
    """.strip(),
    output_schema = OutlineSchema,
    output_key="blog_outline"
)
