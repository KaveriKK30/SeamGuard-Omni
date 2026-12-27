"""Average precision on illustrative binary anomaly labels, including tied scores."""
def average_precision(rows):
    positives = sum(label for score, label in rows)
    if not positives:
        raise ValueError("At least one positive example is required")
    found = seen = 0
    ap = 0.0
    for threshold in sorted({score for score, label in rows}, reverse=True):
        group = [label for score, label in rows if score == threshold]
        found += sum(group)
        seen += len(group)
        ap += (sum(group) / positives) * (found / seen)
    return ap


if __name__ == "__main__":
    examples = [(0.96, 1), (0.88, 0), (0.76, 1), (0.41, 1), (0.13, 0)]
    print(f"Average precision on sample data = {average_precision(examples):.3f}")
