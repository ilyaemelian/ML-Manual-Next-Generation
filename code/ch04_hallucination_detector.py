"""
Chapter 4: The Hallucination Economy — Consistency-Based Hallucination Detector

From "Machine Learning: Manual for the Next Generation" by Ilya Emelianov (2026)

This script implements a simple but effective hallucination detection pipeline:
1. Ground answers strictly in provided context
2. Sample multiple answers to the same question
3. Check consistency — inconsistent answers signal hallucination risk

Requirements: pip install anthropic
Set ANTHROPIC_API_KEY environment variable before running.
"""

import anthropic
import json

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-20250514"


def grounded_answer(question: str, context: str) -> str:
    """Generate answer strictly from provided context."""
    resp = client.messages.create(
        model=MODEL, max_tokens=512, temperature=0.2,
        messages=[{"role": "user", "content":
            f"Answer ONLY from the context below. "
            f"If the answer is not there, say 'Cannot answer from sources.'\n\n"
            f"CONTEXT:\n{context}\n\nQUESTION: {question}"}]
    )
    return resp.content[0].text


def consistency_check(question: str, context: str, n: int = 3) -> dict:
    """Sample N answers, then judge consistency."""
    answers = [grounded_answer(question, context) for _ in range(n)]

    judgment = client.messages.create(
        model=MODEL, max_tokens=256, temperature=0,
        messages=[{"role": "user", "content":
            f"You are a hallucination detector. Compare these {n} answers "
            f"to the same question.\n"
            f"Reply ONLY with JSON: "
            f'{{"consistent": true/false, "confidence": 0.0-1.0, '
            f'"answer": "consensus or best answer"}}\n\n'
            f"Question: {question}\nAnswers: {json.dumps(answers)}"}]
    )
    result = json.loads(judgment.content[0].text)
    result["raw_answers"] = answers
    return result


if __name__ == "__main__":
    context = """
    The Eiffel Tower was completed in 1889 for the World's Fair.
    It stands 330 meters tall in Paris, designed by Gustave Eiffel.
    """

    # Safe question — answer is in the context
    safe = consistency_check("When was the Eiffel Tower built?", context)
    print(f"Consistent: {safe['consistent']} | Confidence: {safe['confidence']:.0%}")
    print(f"Answer: {safe['answer']}\n")

    # Risky question — answer is NOT in the context (hallucination territory)
    risky = consistency_check("Who was the first person to climb it?", context)
    print(f"Hallucination risk: {not risky['consistent']}")
    print(f"Answer: {risky['answer']}")
