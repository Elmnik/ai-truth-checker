from true_lies import TruthValidator

# Intención original del paso del test
original_step_intent = "Hacer clic en el botón principal de 'Confirmar Pago y Procesar Orden'"

# Propuesta del motor de Self-Healing cuando falla el selector de la UI
healed_element_proposal = "Elemento interactivo con texto 'Cancelar Transacción' y clase btn-secondary"

validator = TruthValidator(threshold=0.65)

result = validator.check(
    candidate=healed_element_proposal,
    ground_truth=original_step_intent
)

print(f"--- 02: Self-Healing Guardrail ---")
print(f"Similarity Score: {result.score}")
print(f"Is Proposal Safe?: {not result.is_hallucination}")

if result.is_hallucination:
    print("🛑 BLOCKED: El motor de Self-Healing intentó interactuar con un elemento no equivalente.")
else:
    print("✅ APPROVED: La corrección de UI conserva la intención del test.")

    #Este script evalúa la intención semántica cuando un agente de self-healing 
    # intenta corregir un localizador de UI fallido (por ejemplo, cuando cambia un ID o clase en el DOM),
    # asegurando que no haga clic en el botón equivocado.