import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
def call_llm(system,user):
    client=Groq(api_key=os.environ['GROQ_API_KEY'],max_retries=3)
    r=client.chat.completions.create(model=os.getenv('GROQ_MODEL','openai/gpt-oss-20b'),messages=[{'role':'system','content':system},{'role':'user','content':user}],temperature=0,max_completion_tokens=1024)
    return r.choices[0].message.content or '',r.usage.prompt_tokens,r.usage.completion_tokens
