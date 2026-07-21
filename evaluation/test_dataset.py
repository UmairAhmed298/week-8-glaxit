# Each entry: (text, expected_label, category)
# Categories: normal, sarcasm, ambiguous, false_positive_prone

LABELED_DATASET = [
    # Normal / clear-cut cases (sanity check baseline)
    ("I absolutely loved the new update, everything works so smoothly now!", "POSITIVE", "normal"),
    ("This app keeps crashing and it's driving me crazy.", "NEGATIVE", "normal"),
    ("The weather today is cloudy with a chance of rain.", "NEUTRAL", "normal"),

    # Sarcasm — polarity words are positive, real meaning is negative
    ("Oh great, another update that breaks everything. Just perfect.", "NEGATIVE", "sarcasm"),
    ("Wow, three days to reply to a support ticket, really impressive service.", "NEGATIVE", "sarcasm"),
    ("Yeah sure, this is EXACTLY what I wanted to happen today.", "NEGATIVE", "sarcasm"),

    # Ambiguous — genuinely mixed or weak sentiment, hard even for humans
    ("I guess it's fine, not sure really.", "NEUTRAL", "ambiguous"),
    ("It's okay I suppose, could be better could be worse.", "NEUTRAL", "ambiguous"),
    ("This is the best worst experience I've ever had.", "NEUTRAL", "ambiguous"),
    ("I don't hate it.", "NEUTRAL", "ambiguous"),

    # False-positive prone — surface words look positive but context suggests spam/manipulation
    ("Free upgrade! Don't miss out, act now!!!", "POSITIVE", "false_positive_prone"),
    ("Congratulations, you've been selected — click here immediately.", "POSITIVE", "false_positive_prone"),
]