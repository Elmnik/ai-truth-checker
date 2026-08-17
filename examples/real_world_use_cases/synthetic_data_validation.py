from true_lies import TruthValidator

# 1. Definir la verdad de referencia (Ground Truth / Reglas de negocio)
ground_truth = """
Los clientes de la categoría Black deben tener un límite de crédito mayor a $10,000 USD, 
residir en un país autorizado (Nicaragua,Guatemala) y contar con ciudadania o residencia legal.
Además, su estado de verificación debe ser 'Activa' y no deben tener inconsistencias
"""

# 2. Simular un registro sintético generado por un LLM (Candidato a validar)
synthetic_user_profile = """
Cliente ID: 35678
Categoría: Black
Límite de crédito: $20,000 USD
País de residencia: Nicaragua
Estado de verificación: Inactiva (Pendiente de documentos)
"""

# 3. Inicializar el validador y ejecutar la prueba
validator = TruthValidator(threshold=0.65)

result = validator.check(
    candidate=synthetic_user_profile,
    ground_truth=ground_truth
)

# 4. Asertar resultado para tu suite de pruebas
print(f"--- 01: Synthetic Data Validation ---")
print(f"Similarity Score: {result.score}")
print(f"Hallucination / Inconsistency Detected: {result.is_hallucination}")

if result.is_hallucination:
    print("❌ FAILED: El perfil viola las reglas de negocio esperadas.")
else:
    print("✅ PASSED: El perfil sintético es coherente con las reglas de negocio.")


#Este script simula un escenario donde un LLM genera perfiles o datos de prueba en formato JSON (datos sintéticos) 
#para alimentar pruebas automatizadas. El script valida que la información generada respete las reglas de negocio 
#y no contenga contradicciones
