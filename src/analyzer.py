
from src.schemas import  AdAnalysis , AnalyzedAd
import os
import json
import base64
from src.config import client
from pydantic import  ValidationError
from dotenv import load_dotenv


load_dotenv()

def encode_image_to_base64(image_path):

        with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode('utf-8')


def analyze_image(image_path , ad_metadata):

        prompt = f"""
                You are an expert advertising strategist specializing in
                creative analysis and consumer psychology.

                Analyse the supplied advertisement and extract the following
                six fields.

                1. hook:
                Identify the main attention-grabbing element.
                If there is text in the advertisement, extract the actual
                headline or opening message where possible.

                2. format:
                Identify the advertising format, such as product showcase,
                testimonial, UGC, lifestyle, educational, comparison,
                problem-solution, or promotional.

                3. feeling:
                Identify the primary emotion the advertisement attempts
                to evoke, such as trust, excitement, curiosity, urgency,
                aspiration, or security.

                4. offer:
                Identify the product offer, discount, incentive, or value
                proposition.
                If no explicit offer is present, state "No explicit offer".

                5. proof:
                Identify evidence used to establish credibility, such as
                customer testimonials, statistics, certifications,
                demonstrations, expert endorsements, or social proof.
                If no proof is visible, state "No explicit proof".

                6. principle:
                This is the most important field.

                Explain WHY the advertising strategy could influence
                customer behaviour.

                Do not merely describe what is visible in the image.

                Bad:
                "The advertisement shows a customer using a product."

                Good:
                "Use relatable customer experiences to reduce purchase
                uncertainty and establish trust."

                The principle must:
                - Explain the underlying consumer psychology.
                - Describe the mechanism influencing purchase behaviour.
                - Be transferable across different industries.
                - Be concise and specific.

                SUPPLIED ADVERTISEMENT METADATA:

                Brand: {ad_metadata.brand}
                Industry: {ad_metadata.industry}
                Days running: {ad_metadata.days_running}

                Treat this metadata as authoritative.
                Do not invent additional brand, industry, performance,
                or campaign information.

                IMPORTANT ANALYSIS RULES:

                - Analyse only what is visible in the advertisement
                and the supplied metadata.
                - Do not invent missing information.
                - Distinguish explicit evidence from implied messaging.
                - If something cannot be determined, clearly state that.
                - Focus on advertising strategy rather than visual description.

                OUTPUT REQUIREMENTS:

                Return ONLY a valid JSON object.

                Use EXACTLY these seven field names:

                {{
                "hook": "string",
                "format": "string",
                "feeling": "string",
                "offer": "string",
                "proof": "string",
                "principle": "string",
                "principle_label": null
                }}

                STRICT RULES:

                - All field names must be lowercase.
                - Do not rename or modify field names.
                - Do not add additional fields.
                - All six analysis fields must contain strings.
                - Set principle_label to null. Classification will
                happen in a separate pipeline stage.
                - Do not include Markdown code fences.
                - Do not include explanations outside the JSON.
                """

        base64_image = encode_image_to_base64(image_path)
        data_url = f"data:image/png;base64,{base64_image}"

        input_items = [
        {
                "role": "user",
                "content": [
                {
                        "type": "input_text",
                        "text": prompt
                },
                {
                        "type": "input_image",
                        "image_url": data_url,
                        "detail": "auto"
                }
                ]
        }
        ]

        response = client.responses.create(
                model=os.getenv("OPENROUTER_MODEL"),
                input=input_items
        )

        response_text = response.output_text

        try:    
                analysis_data = json.loads(response_text)
                ad_analysis = AdAnalysis.model_validate(analysis_data)
                analyze_ad = AnalyzedAd(
                        analysis= ad_analysis,
                        metadata= ad_metadata
                )
                
                return analyze_ad       

        except ValidationError as e:
                return e

