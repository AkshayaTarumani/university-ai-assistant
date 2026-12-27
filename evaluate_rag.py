
import time
import psutil
import os
import csv

from test_questions import test_questions
from rag_pipeline import load_resources, get_answer

print("Loading RAG system...")

embedding_model, index, chunks, llm = load_resources()

process = psutil.Process(os.getpid())

results = []

all_questions = []

for category, questions in test_questions.items():
    for question in questions:
        all_questions.append((category, question))

print("\nStarting evaluation...")
print("Total questions:", len(all_questions))

for number, (category, question) in enumerate(all_questions, start=1):

    memory_before = process.memory_info().rss / (1024 * 1024)

    start_time = time.time()

    answer, sources = get_answer(
        question,
        embedding_model,
        index,
        chunks,
        llm
    )

    end_time = time.time()

    memory_after = process.memory_info().rss / (1024 * 1024)

    response_time = end_time - start_time

    print(f"\nQuestion {number}/25")
    print("Category:", category)
    print("Question:", question)
    print("Answer:", answer)
    print("Response time:", round(response_time, 2), "seconds")
    print("RAM usage:", round(memory_after, 2), "MB")

    results.append({
        "id": number,
        "category": category,
        "question": question,
        "answer": answer,
        "source_pages": ", ".join(map(str, sources)),
        
        "response_time_seconds": round(response_time, 2),
        "ram_usage_mb": round(memory_after, 2)
    })

with open("evaluation_results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "id",
            "category",
            "question",
            "answer",
            "source_pages",
            "response_time_seconds",
            "ram_usage_mb"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

average_time = sum(
    item["response_time_seconds"] for item in results
) / len(results)

peak_memory = max(item["ram_usage_mb"] for item in results)

print("\n========== EVALUATION SUMMARY ==========")
print("Total questions:", len(results))
print("Average response time:", round(average_time, 2), "seconds")
print("Peak RAM usage:", round(peak_memory, 2), "MB")
print("Results saved to evaluation_results.csv")
