
# Prompt 01: AI Image Description

**Task:** Ask AI to analyse an uploaded image and describe its contents in simple and clear language.

## Weak prompt (before)

```text
Describe this image.
```

## Improved prompt (after)

```text
ROLE:
Act as an AI image analysis assistant.

TASK:
Analyse the uploaded image and describe what is shown.

CONTEXT:
The image may contain objects, text, people, diagrams or computer screens.

INSTRUCTIONS / CONSTRAINTS:
- Identify the main subject.
- Mention important visible details.
- Do not assume information that is not visible.
- Do not invent details.
- Keep the description within 3 to 4 sentences.

FORMAT / AUDIENCE / TONE:
Use simple English, short sentences and a clear description suitable for students.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 3 | 3 | 4 | 3 |
| ChatGPT | after | 5 | 5 | 5 | 5 |
| Gemini | before | 4 | 3 | 4 | 4 |
| Gemini | after | 5 | 5 | 5 | 5 |
| Claude | before | 4 | 4 | 4 | 4 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before |  | |  | |
| Copilot | after | | | | |

## Failure observed

The weak prompt sometimes generated very short or incomplete descriptions. It did not clearly explain which details should be included.

## Change made

Added a role, specific task, clear instructions, limitations and output format.

## Result after change

Improved

## Honest conclusion

The improved prompt produced more structured and detailed descriptions. Giving clear instructions helped the AI understand exactly what was expected.
