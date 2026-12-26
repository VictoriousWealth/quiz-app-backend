"""Local cloze questions for the public deployment; no external AI calls."""
import random
import re
import uuid

from fastapi import HTTPException


def practice_quiz(text, previous=()):
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    vocabulary = list(dict.fromkeys(re.findall(r"\b[A-Za-z]{4,}\b", text.lower())))
    if len(vocabulary) < 4:
        raise HTTPException(422, "Include at least four distinct words of four or more letters.")
    used = set(previous)
    questions = []
    for sentence in sentences:
        for chunk in re.findall(r".{1,320}(?:\s|$)|.{1,320}", sentence.strip()):
            words = sorted(set(re.findall(r"\b[A-Za-z]{4,}\b", chunk.lower())), key=lambda w: (-len(w), w))
            for word in words:
                question = re.sub(r"\b" + word + r"\b", "____", chunk, flags=re.I)
                if question in used:
                    continue
                used.add(question)
                options = random.sample([w for w in vocabulary if w != word], 3) + [word]
                random.shuffle(options)
                questions.append({"id": str(uuid.uuid4()), "question": question,
                                  "answer": word, "options": options, "explanation": chunk.strip()})
                if len(questions) == 5:
                    return questions
    if not questions:
        raise HTTPException(422, "No new questions remain. Try a longer document.")
    return questions
