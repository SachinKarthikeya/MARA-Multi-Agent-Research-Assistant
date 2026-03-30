from llm_config import call_llm

def analysis(research_data):
    prompt = f"""

    You are an expert analyst. 
    
    Analyze the following research data and extract:
    - Key insights
    - Important trends
    - Any contradictions 
    
    Data: {research_data}
    """
    return call_llm(prompt)