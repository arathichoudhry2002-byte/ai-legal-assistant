def simplify_sentence(sentence):
    sentence = sentence.lower()

    replacements = {
        "shall": "must",
        "agrees to": "will",
        "reserves the right": "can",
        "terminate": "end",
        "prior notice": "advance notice",
        "liable": "responsible",
        "breach of contract": "breaking the agreement",
        "disclose": "share",
        "confidential information": "private information",
        "legal action": "court action",
    }

    for key, value in replacements.items():
        sentence = sentence.replace(key, value)

    return sentence.capitalize()


def analyze_document(text):
    text = text[:2000]

    sentences = text.split(".")

    seen = set()
    clean_points = []

    for s in sentences:
        s = s.strip()

        if not s or s.isdigit() or len(s) < 5:
            continue

        if s not in seen:
            seen.add(s)
            clean_points.append(s)

    summary = ""

    for i, point in enumerate(clean_points[:8], 1):
        simple = simplify_sentence(point)
        summary += f"{i}. {simple}\n\n"

    # Risk detection
    risk_keywords = [
        "penalty", "termination", "liability",
        "breach", "fine", "lawsuit", "obligation"
    ]

    risks_found = []

    for line in clean_points:
        for word in risk_keywords:
            if word.lower() in line.lower():
                risks_found.append(line)
                break

    risks = "\n\n".join(risks_found[:5]) if risks_found else "No major risks detected"

    return summary, risks