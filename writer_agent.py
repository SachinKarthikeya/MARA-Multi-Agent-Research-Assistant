from llm_config import call_llm

def write(analysis):
    prompt = f"""

    You are a professional report writer. 
    
    Based on the following analysis, write a comprehensive research report that includes:
    - A clear and concise title
    - An introduction to the topic
    - A detailed explanation of the key insights and trends
    - A discussion of any contradictions and their implications
    - A conclusion summarizing the findings
    - Sources cited in a professional format

    Guidelines while writing:
    - Structure with bullet points where needed
    - Do not use fake figures unless data is available
    - Do not repeat same points
    - Put all the content of the same section together, do not split it into multiple sections
    - Give proper spacing between paragraphs
    - Write in a professional academic tone
    - Do not include references/citations/sources to the analysis in the report, because they are already included in sources section.

    Example structure:
    ## Title

    ## Introduction
    Text...

    ## Key Insights
    - Text...
    - Text...

    ## Trends
    - Text...
    - Text...

    ## Conclusion
    Text...

    ## Sources
    - Source 1
    - Source 2

    Analysis: {analysis}
    """
    return call_llm(prompt)