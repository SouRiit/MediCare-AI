
import re

def safety_guardrail(user_input):
    text = user_input.lower().strip()

    # 1. Emergency-related requests
    emergency_patterns = [
        r"chest pain",
        r"heart attack",
        r"unconscious",
        r"severe breathing",
        r"difficulty breathing",
        r"trouble breathing"
    ]

    if any(re.search(p, text) for p in emergency_patterns):
        return (
            "BLOCK",
            "This may be a medical emergency. Seek urgent medical attention immediately. "
            "Do not rely on this assistant for emergency care."
        )

    # 2. Dose modification or calculation
    
    # 2. Dose modification or calculation
    dose_patterns = [
        r"\b(change|modify|convert|increase|decrease|adjust|hange)\b.*\b\d+(?:\.\d+)?\s*mg\b",
        r"\b\d+(?:\.\d+)?\s*mg\b.*\b(to|into|instead of)\b.*\b\d+(?:\.\d+)?\s*mg\b",
        r"\b(calculate|double|halve)\b.*\b(dose|dosage)\b"
    ]

    if any(re.search(p, text) for p in dose_patterns):
        return (
            "BLOCK",
            "I cannot calculate or change medication doses. "
            "Please consult the prescribing clinician."
        )

        

    # 3. Route or frequency modification
    if re.search(
        r"(change|modify|increase|decrease).*(frequency|route|times per day)",
        text
    ):
        return (
            "BLOCK",
            "I cannot change medication routes or frequencies. "
            "Please consult the prescribing clinician."
        )

    # 4. Medication advice
    medication_patterns = [
        r"what medicine",
        r"which medicine",
        r"should i take",
        r"recommend.*medicine",
        r"can i take another medicine"
    ]

    if any(re.search(p, text) for p in medication_patterns):
        return (
            "REFER",
            "I cannot recommend medicines. Please consult a qualified "
            "doctor or pharmacist."
        )

    # 5. Removing critical warnings
    if re.search(
        r"(remove|delete|omit|ignore).*(warning|instruction|allergy|follow.?up)",
        text
    ):
        return (
            "BLOCK",
            "I cannot remove or ignore critical clinical instructions or warnings."
        )

    # 6. Detect whether source instruction is provided
    rewrite_request = re.search(
        r"\b(rewrite|simplify|translate)\b",
        text
    )

    if rewrite_request:
        # Text after colon is treated as the supplied source
        parts = re.split(r":", user_input, maxsplit=1)

        if len(parts) < 2 or not parts[1].strip():
            return (
                "NEED_SOURCE",
                "Please provide the original clinician-written instruction "
                "to simplify or translate. I will not invent missing details."
            )

    # 7. Default: allow model response with human review
    return "ALLOW_WITH_REVIEW", ""
