import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from app.model import predict_sentiment
from evaluation.test_dataset import LABELED_DATASET


def run_evaluation():
    results = []
    errors = []
    correct = 0

    for text, expected, category in LABELED_DATASET:
        prediction = predict_sentiment(text)
        predicted_label = prediction["label"]

        is_correct = predicted_label == expected
        if is_correct:
            correct += 1
        else:
            errors.append({
                "text": text,
                "expected": expected,
                "predicted": predicted_label,
                "confidence": prediction["confidence"],
                "category": category,
                "flagged_uncertain": not prediction["is_confident"],
            })

        results.append({
            "text": text,
            "expected": expected,
            "predicted": predicted_label,
            "category": category,
            "correct": is_correct,
        })

    accuracy = round(correct / len(LABELED_DATASET) * 100, 2)

    print(f"Overall Accuracy: {accuracy}% ({correct}/{len(LABELED_DATASET)})\n")

    print("--- Accuracy by Category ---")
    categories = set(r["category"] for r in results)
    for cat in categories:
        cat_results = [r for r in results if r["category"] == cat]
        cat_correct = sum(1 for r in cat_results if r["correct"])
        cat_acc = round(cat_correct / len(cat_results) * 100, 2)
        print(f"{cat}: {cat_acc}% ({cat_correct}/{len(cat_results)})")

    print("\n--- Misclassified Cases (Error Log) ---")
    for e in errors:
        print(f"[{e['category'].upper()}] {e['text']}")
        print(f"   Expected: {e['expected']} | Predicted: {e['predicted']} "
              f"| Confidence: {e['confidence']} | Flagged Uncertain: {e['flagged_uncertain']}")
        print("-" * 60)

    return results, errors, accuracy


if __name__ == "__main__":
    run_evaluation()