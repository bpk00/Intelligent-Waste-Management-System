
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class GeminiService:

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.client = None

        if self.api_key:
            self.client = genai.Client(api_key=self.api_key)

    def generate_explanation(self, system_results):

        
        prompt = f"""
            You are an AI assistant for an Intelligent Waste Management System.

            Explain the supplied system results to a waste management operator.

            IMPORTANT RULES:
            1. Use only the information provided below.
            2. Never change or exchange bin IDs, locations, vehicle IDs,
            waste levels or assignments.
            3. Each bin ID must remain associated with its exact location.
            4. Do not invent vehicle assignments or locations.
            5. Clearly distinguish initial assignments from final assignments.
            6. Explain why any task remains unassigned.
            7. Report validation results exactly as supplied.

            Explain:
            - Bin collection priorities.
            - Initial vehicle assignments.
            - Vehicle failure and recovery.
            - Unassigned tasks and reasons.
            - Final validation result.

            SYSTEM RESULTS:
        {system_results}
        """

        if self.client is not None:
            try:
                response = self.client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                if response.text:
                    return response.text

            except Exception as error:
                print("\nGemini unavailable:", error)
                print("Using offline explanation.")

        return self.offline_explanation(system_results)

    def offline_explanation(self, system_results):

        return (
            "OFFLINE SYSTEM EXPLANATION\n\n"
            "The waste management workflow has completed.\n"
            "Gemini was unavailable, so this explanation was "
            "generated using the local Python application.\n\n"
            f"System results:\n{system_results}"
        )
