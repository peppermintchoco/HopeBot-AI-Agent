import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load the API key
load_dotenv()

# Get the API key
api_key = os.getenv('OPENAI_API_KEY')

# Check if the API key loaded
if api_key:
    print(f'API key successfully loaded. API key: {api_key[:10]}')
else:
    print(f'API key was not successfully loaded. Please check the .env file.')
    exit()

# Create LLM
model = 'gpt-3.5-turbo'
llm = ChatOpenAI(
    model = model,
    api_key = os.getenv('OPENAI_API_KEY')
)

# Test 1: PHQ-9 Knowledge
print('Test 1: PHQ-9 Knowledge')
response = llm.invoke('What is a PHQ-9 score of 18 categorized as?')
print(f'Answer = {response.content}\n')

# Test 2: Basic Urgency Assessment
print('Test 2: Basic Urgency Assessment')
response = llm.invoke("""
                     A patient has moderately severe depression (PHQ-9 = 25).
                      They work full-time and have childcare responsibilities.
                      Should they:
                      a) Be seen within 48 hours
                      b) Be seen within 1-2 weeks
                      c) Be seen within 4 weeks
                      Explain your reasoning.
                      """)
print(f'Answer = {response.content}')