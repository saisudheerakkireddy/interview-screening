from backend.config import settings
import json

try:
    import google.generativeai as genai
except Exception:
    genai = None

if genai and settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)

def _sample_questions(category: str, num_questions: int) -> list[dict]:
    base_questions = [
        {
            "question_text": f"What is a core concept in {category}?",
            "options": ["Abstraction", "Randomization", "Compilation", "Serialization"],
            "correct_answer": "Abstraction",
            "difficulty": "easy",
        },
        {
            "question_text": f"Which practice improves code quality in {category} projects?",
            "options": ["Code reviews", "Ignoring tests", "Disabling linting", "Avoiding documentation"],
            "correct_answer": "Code reviews",
            "difficulty": "easy",
        },
        {
            "question_text": f"In {category}, what is the best way to diagnose production issues?",
            "options": ["Observability", "Guessing", "Hardcoding", "Skipping logs"],
            "correct_answer": "Observability",
            "difficulty": "medium",
        },
        {
            "question_text": f"Which approach scales better for large {category} systems?",
            "options": ["Modular architecture", "Single huge file", "No separation of concerns", "Global mutable state"],
            "correct_answer": "Modular architecture",
            "difficulty": "medium",
        },
        {
            "question_text": f"What is a key security principle in {category} applications?",
            "options": ["Least privilege", "Shared root credentials", "Hardcoded secrets", "Open CORS to all"],
            "correct_answer": "Least privilege",
            "difficulty": "hard",
        },
    ]
    if num_questions <= len(base_questions):
        return base_questions[:num_questions]
    repeated = []
    while len(repeated) < num_questions:
        repeated.extend(base_questions)
    return repeated[:num_questions]

def _normalize_questions(items: list[dict], category: str, num_questions: int) -> list[dict]:
    valid_questions = []
    for item in items:
        options = item.get("options") if isinstance(item, dict) else None
        if not isinstance(options, list) or len(options) < 4:
            continue
        normalized_options = [str(opt).strip() for opt in options[:4]]
        correct_answer = str(item.get("correct_answer", "")).strip()
        if correct_answer not in normalized_options:
            continue
        valid_questions.append(
            {
                "question_text": str(item.get("question_text", "")).strip(),
                "options": normalized_options,
                "correct_answer": correct_answer,
                "difficulty": str(item.get("difficulty", "medium")).lower(),
            }
        )

    if len(valid_questions) < num_questions:
        fallback_needed = num_questions - len(valid_questions)
        valid_questions.extend(_sample_questions(category, fallback_needed))
    return valid_questions[:num_questions]

def generate_interview_questions(category: str, num_questions: int = 10) -> list[dict]:
    if num_questions <= 0:
        return []

    if not settings.GEMINI_API_KEY or genai is None:
        return _sample_questions(category, num_questions)

    try:
        model = genai.GenerativeModel("gemini-1.5-pro")
        prompt = f"""
Generate exactly {num_questions} interview questions for category: {category}.
Return ONLY valid JSON as an array of objects.
Each object must contain:
- question_text (string)
- options (array of exactly 4 strings)
- correct_answer (must match one of options exactly)
- difficulty (easy|medium|hard)
"""
        response = model.generate_content(prompt)
        raw_text = (response.text or "").strip()
        if raw_text.startswith("```"):
            raw_text = raw_text.strip("`")
            raw_text = raw_text.replace("json", "", 1).strip()
        raw_data = json.loads(raw_text)
        if not isinstance(raw_data, list):
            raise ValueError("Gemini response is not a list.")
        return _normalize_questions(raw_data, category, num_questions)
    except Exception:
        return _sample_questions(category, num_questions)

def generate_candidate_critique(responses_data: list, score: float) -> str:
    """
    Given a candidate's responses and score, generate an AI critique.
    responses_data: List of dicts e.g., [{"question": "...", "chosen": "A", "correct": "B"}, ...]
    """
    if not settings.GEMINI_API_KEY or genai is None:
        return "AI Critique unavailable: Gemini API key not configured."

    try:
        model = genai.GenerativeModel('gemini-1.5-pro')
        
        prompt = f"You are an expert technical interviewer. The candidate scored {score}% on their test.\n\n"
        prompt += "Here are their answers to the questions:\n"
        for i, item in enumerate(responses_data):
            prompt += f"{i+1}. Q: {item.get('question')}\n"
            prompt += f"   Candidate chose: {item.get('chosen')} | Correct answer: {item.get('correct')}\n"
            
        prompt += "\nProvide a brief, constructive 3-paragraph critique on their performance, highlighting their strengths and what topics they should review."
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"AI Critique generation failed: {str(e)}"
