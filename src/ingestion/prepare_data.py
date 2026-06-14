"""
Prepares a clean subset of Stack Overflow Python Q&A data for RAG ingestion.

Strategy:
- Filter questions with Score >= 5 (quality filter)
- For each question, pick the highest-scored answer with Score >= 2
- Clean HTML from Body fields
- Limit to top N pairs by question score (configurable)
"""
import pandas as pd
import re
import html
import json
from pathlib import Path

MIN_QUESTION_SCORE = 5
MIN_ANSWER_SCORE = 2
MAX_PAIRS = 3000


def clean_html(text: str) -> str:
    """Remove HTML tags and decode entities."""
    if not isinstance(text, str):
        return ""
    text = html.unescape(text)
    text = re.sub(r'<pre><code>', '\n```\n', text)
    text = re.sub(r'</code></pre>', '\n```\n', text)
    text = re.sub(r'<code>', '`', text)
    text = re.sub(r'</code>', '`', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def main():
    print("Loading questions...")
    questions = pd.read_csv(
        'Questions.csv',
        encoding='latin-1',
        usecols=['Id', 'Score', 'Title', 'Body'],
    )

    print("Loading answers...")
    answers = pd.read_csv(
        'Answers.csv',
        encoding='latin-1',
        usecols=['Id', 'ParentId', 'Score', 'Body'],
    )

    print(f"Total questions: {len(questions)}")
    print(f"Total answers: {len(answers)}")

    # Filter high quality questions
    questions = questions[questions['Score'] >= MIN_QUESTION_SCORE]
    print(f"Questions after score filter: {len(questions)}")

    # Sort by score descending, take top N
    questions = questions.sort_values('Score', ascending=False).head(MAX_PAIRS * 2)

    # Filter answers
    answers = answers[answers['Score'] >= MIN_ANSWER_SCORE]

    # For each question, find best answer
    pairs = []
    answers_grouped = answers.groupby('ParentId')

    for _, q in questions.iterrows():
        q_id = q['Id']
        if q_id not in answers_grouped.groups:
            continue

        q_answers = answers_grouped.get_group(q_id)
        best_answer = q_answers.loc[q_answers['Score'].idxmax()]

        title = clean_html(q['Title'])
        question_body = clean_html(q['Body'])
        answer_body = clean_html(best_answer['Body'])

        if not answer_body.strip() or not question_body.strip():
            continue

        pairs.append({
            "question_id": str(q_id),
            "title": title,
            "question": question_body,
            "answer": answer_body,
            "question_score": int(q['Score']),
            "answer_score": int(best_answer['Score']),
        })

        if len(pairs) >= MAX_PAIRS:
            break

    print(f"Final Q&A pairs: {len(pairs)}")

    # Save to JSON
    output_path = Path("qa_dataset.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(pairs, f, indent=2)

    print(f"Saved to {output_path}")
    print(f"\nSample pair:")
    print(json.dumps(pairs[0], indent=2)[:1000])


if __name__ == "__main__":
    main()