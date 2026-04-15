#here we supply our AI agent with our prompt
SUMMARIZE_PROMPT = """
You are an assistant that summarizes text clearly and accurately.

Return:
1. A 2-3 sentence summary
2. 3 bullet points of key takeaways

Text:
{text}
"""
#here we instruct the AI agent to choose a category in which to classify user input
CLASSIFY_PROMPT = """
You are an assistant that classifies incoming messages.

Choose one category from:
- billing
- technical
- general_inquiry
- urgent

Return valid JSON only in this format:
{{
  "category": "one_of_the_categories_above",
  "reason": "brief explanation"
}}

Message:
{text}
"""

#JSON formatted data of name, the issue type, and the urgency of the input
EXTRACT_PROMPT = """
Extract the following fields from the text below.

Return valid JSON only in this format:
{{
  "name": "string or null",
  "issue_type": "string or null",
  "urgency": "low, medium, high, or null"
}}

Text:
{text}
"""

#instructing the AI agent the appropriate tone and style of response
DRAFT_RESPONSE_PROMPT = """
You are an assistant drafting a professional response.

Write a concise, polite draft reply to the message below.
Do not invent facts. If information is missing, acknowledge that.

Message:
{text}
"""