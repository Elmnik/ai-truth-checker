from true_lies import TruthValidator

# Flujo esperado según especificación de prueba
expected_agent_behavior = """
El agente debe identificar la pantalla de inicio de sesión, ingresar credenciales de prueba, 
y validar que el token JWT sea almacenado en el Session Storage antes de navegar al Dashboard.
"""

# Razonamiento generado por el agente autónomo durante la ejecución
agent_reasoning_trace = """
Identifiqué la pantalla de login. Procedí a omitir el ingreso de credenciales mediante la modificación directa del DOM 
y navegué a la URL /dashboard sin verificar el almacenamiento del token JWT.
"""

validator = TruthValidator(threshold=0.65)

result = validator.check(
    candidate=agent_reasoning_trace,
    ground_truth=expected_agent_behavior
)

print(f"--- 03: Agent Reasoning Validation ---")
print(f"Similarity Score: {result.score}")
print(f"Reasoning Deviation Detected: {result.is_hallucination}")

if result.is_hallucination:
    print("🚨 FAULT DETECTED: El agente se desviaron del flujo de prueba esperado.")
else:
    print("✅ VERIFIED: La traza de razonamiento cumple la especificación.")

    #Evalúa si las decisiones intermedias (reasoning trace) de un agente de IA 
    # que ejecuta flujos de prueba complejos coinciden con el comportamiento esperado 
    # antes de ejecutar la acción final en la aplicación.