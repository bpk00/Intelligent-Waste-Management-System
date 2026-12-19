
from services.gemini_service import GeminiService

gemini = GeminiService()

test_results = """
Vehicle failure: V002
Recovered tasks: 1
Unassigned tasks: B003
Final validation: False
"""

explanation = gemini.generate_explanation(test_results)

print("\n--- AI OPERATOR EXPLANATION ---")
print(explanation)
