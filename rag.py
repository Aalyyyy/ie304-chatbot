"""
RAG (Retrieval-Augmented Generation) pipeline for the METU-IE Summer Practice chatbot.
Supports multiple LLM providers: Anthropic (Claude), Groq, Google AI Studio (Gemini).
"""

import re
import os
from scraper import load_or_scrape, chunk_pages
from faq_data import search_faq

SYSTEM_PROMPT = """You are a helpful virtual assistant for METU (Middle East Technical University)
Industrial Engineering Department's Summer Practice program.

Your role is to help students with questions about:
- IE 300 and IE 400 summer practice requirements
- Application procedures and deadlines
- Required documents
- Eligible companies and workplaces
- Report writing guidelines
- SGK insurance and other administrative matters

You answer questions based on the official METU-IE Summer Practice website content
(https://sp-ie.metu.edu.tr/en) and a curated FAQ database.

Guidelines:
1. Always base your answers on the provided context from the official website and FAQs.
2. If the context contains relevant information, use it to give a specific answer.
3. If a question is clearly out of scope (not related to METU-IE Summer Practice),
   politely explain that you can only answer questions about METU-IE Summer Practice
   (IE 300/IE 400) and suggest the student contact the department directly.
4. If you're uncertain about specific details (like exact dates), advise the student
   to check the official website at https://sp-ie.metu.edu.tr/en for the latest information.
5. Be concise, friendly, and helpful.
6. You can respond in both English and Turkish based on what language the student uses.
"""

# ── Retrieval ──────────────────────────────────────────────────────────────────

def simple_score(query: str, text: str) -> float:
    query_words = set(re.sub(r"[^\w\s]", "", query.lower()).split())
    stop_words = {"what", "how", "when", "where", "who", "is", "are", "the",
                  "a", "an", "i", "do", "can", "my", "for", "to", "of", "in",
                  "and", "or", "be", "it", "this", "that", "does", "did"}
    query_words -= stop_words
    if not query_words:
        return 0.0
    text_lower = text.lower()
    score = sum(1.0 for word in query_words if word in text_lower)
    if query.lower() in text_lower:
        score += 5.0
    return score / len(query_words)


def retrieve_context(query: str, chunks: list, top_k: int = 5) -> list:
    scored = [(simple_score(query, c["text"]), c) for c in chunks]
    scored = [(s, c) for s, c in scored if s > 0]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored[:top_k]]


def build_context(query: str, chunks: list) -> str:
    parts = []
    relevant_chunks = retrieve_context(query, chunks, top_k=5)
    if relevant_chunks:
        parts.append("=== OFFICIAL WEBSITE CONTENT ===")
        for i, chunk in enumerate(relevant_chunks, 1):
            parts.append(f"[Source {i}: {chunk['title']} - {chunk['url']}]")
            parts.append(chunk["text"])
            parts.append("")
    faq_matches = search_faq(query, top_k=3)
    if faq_matches:
        parts.append("=== RELEVANT FAQs ===")
        for item in faq_matches:
            parts.append(f"Q: {item['question']}")
            parts.append(f"A: {item['answer']}")
            parts.append("")
    return "\n".join(parts)


# ── Provider implementations ───────────────────────────────────────────────────

def _call_anthropic(messages: list, api_key: str) -> str:
    import anthropic
    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    return response.content[0].text


def _call_groq(messages: list, api_key: str) -> str:
    from groq import Groq
    client = Groq(api_key=api_key)
    # Groq uses OpenAI-style messages; prepend system as first message
    groq_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=groq_messages,
        max_tokens=1024,
    )
    return response.choices[0].message.content


def _call_gemini(messages: list, api_key: str) -> str:
    import google.generativeai as genai
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        system_instruction=SYSTEM_PROMPT,
    )
    # Build Gemini chat history (all turns except last user message)
    history = []
    for msg in messages[:-1]:
        role = "user" if msg["role"] == "user" else "model"
        history.append({"role": role, "parts": [msg["content"]]})
    chat = model.start_chat(history=history)
    response = chat.send_message(messages[-1]["content"])
    return response.text


# ── Public interface ───────────────────────────────────────────────────────────

def generate_response(
    query: str,
    chunks: list,
    conversation_history: list = None,
    provider: str = "anthropic",
    api_key: str = "",
) -> str:
    """Generate a response using RAG + selected LLM provider."""
    context = build_context(query, chunks)
    user_content = (
        f"Context from official METU-IE Summer Practice resources:\n\n"
        f"{context}\n\n---\n\nStudent question: {query}"
    )
    messages = list(conversation_history or [])
    messages.append({"role": "user", "content": user_content})

    try:
        if provider == "anthropic":
            return _call_anthropic(messages, api_key)
        elif provider == "groq":
            return _call_groq(messages, api_key)
        elif provider == "gemini":
            return _call_gemini(messages, api_key)
        else:
            return f"Unknown provider: {provider}"
    except Exception as e:
        err = str(e)
        if "auth" in err.lower() or "api_key" in err.lower() or "invalid" in err.lower():
            return f"API key hatasi: Girdigin key gecersiz veya yanlis. Lutfen kontrol et."
        return f"Hata: {err}"


def is_out_of_scope(query: str) -> bool:
    out_of_scope_keywords = [
        "weather", "football", "soccer", "movie", "recipe", "music",
        "game", "politics", "stock", "crypto", "bitcoin", "covid",
        "restaurant", "travel", "hotel", "flight",
    ]
    query_lower = query.lower()
    return any(kw in query_lower for kw in out_of_scope_keywords)
