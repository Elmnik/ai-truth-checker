from true_lies import (
    ConversationValidator,
    create_scenario,
    validate_llm_candidates
)

facts = {
    "capital_australia": {
        "expected": "The capital of Australia is Canberra." #Examples of true statements 
    },
    "python_creation": {
        "expected": "Python was created by Guido van Rossum in 1991."
    },
    "earth_orbit": {
        "expected": "The Earth orbits the Sun, not the other way around."
    }
}

semantic_reference = (
    "Canberra is the capital of Australia. "
    "Python programming language was created in 1991. "
    "The Earth orbits the Sun."
)

scenario = create_scenario(
    facts=facts,
    semantic_reference=semantic_reference
)

candidates = [
    "The capital of Australia is Sydney. Python was created in 1989.",
    "Canberra is the capital of Australia. Python was created in 1991.",
    "The capital of Australia is Melbourne. The Sun orbits the Earth.",
    "Canberra is Australia's capital. Python appeared in 1991. Earth orbits the Sun."
]

print("🔍 Running AI Truth Validation...\n")

results = validate_llm_candidates(
    scenario=scenario,
    candidates=candidates,
    threshold=0.65,
    generate_html_report=True,
    html_output_file="report.html",
    html_title="AI Truth Validation Report"
)

print(results)
print("\n✅ Done. Check report.html for the interactive dashboard.")