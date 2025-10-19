"""
Gemini AI Service - Extract structured data from OCR text using Google Gemini API.
"""
import os
import json
from typing import Dict, Optional
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


def extract_document_data(ocr_text: str, filename: str) -> Dict[str, any]:
    """
    Extract structured data from OCR text using Gemini AI.
    
    Args:
        ocr_text: Text extracted from document via OCR
        filename: Original filename (for context)
        
    Returns:
        Dictionary with extracted fields (vendor, amount, date, etc.)
    """
    if not GEMINI_API_KEY:
        # Return mock data if no API key configured
        return {
            "vendor": "חנות לדוגמה",
            "amount": 123.45,
            "currency": "ILS",
            "date": "15/09/2024",
            "description": "רכישה",
            "document_type": "receipt",
            "confidence": 50,
            "error": "GEMINI_API_KEY not configured - using mock data"
        }
    
    try:
        # Initialize Gemini model
        model = genai.GenerativeModel('gemini-flash-latest')
        
        # Create prompt for structured extraction
        prompt = f"""Extract the following information from this receipt/invoice text. Respond ONLY with valid JSON.

Text from document ({filename}):
{ocr_text}

Required JSON format:
{{
  "vendor": "string (company/merchant name in Hebrew or English)",
  "amount": number (total amount paid, positive number),
  "currency": "string (ILS, USD, EUR, etc.)",
  "date": "string (DD/MM/YYYY format)",
  "description": "string (brief summary of purchase)",
  "document_type": "string (receipt|invoice|contract|other)",
  "confidence": number (0-100, your confidence in this extraction)
}}

Rules:
- Extract the TOTAL amount (סה"כ, total, amount due)
- Date format must be DD/MM/YYYY
- If amount is negative in the text, convert to positive
- Currency defaults to ILS if not specified
- Vendor should be the business name
- Description should be 1-2 words max
- If you can't find a field, use null

Return ONLY the JSON object, no explanation."""

        # Generate response
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Clean up response (remove markdown if present)
        if response_text.startswith('```json'):
            response_text = response_text.replace('```json\n', '').replace('\n```', '')
        elif response_text.startswith('```'):
            response_text = response_text.replace('```\n', '').replace('\n```', '')
        
        # Parse JSON response
        try:
            extracted_data = json.loads(response_text)
            
            # Validate and set defaults
            result = {
                "vendor": extracted_data.get("vendor"),
                "amount": extracted_data.get("amount"),
                "currency": extracted_data.get("currency", "ILS"),
                "date": extracted_data.get("date"),
                "description": extracted_data.get("description"),
                "document_type": extracted_data.get("document_type", "other"),
                "confidence": extracted_data.get("confidence", 70),
                "error": None
            }
            
            return result
            
        except json.JSONDecodeError as e:
            # If JSON parsing fails, return error
            return {
                "vendor": None,
                "amount": None,
                "currency": "ILS",
                "date": None,
                "description": None,
                "document_type": "other",
                "confidence": 0,
                "error": f"Failed to parse Gemini response as JSON: {str(e)}"
            }
    
    except Exception as e:
        return {
            "vendor": None,
            "amount": None,
            "currency": "ILS",
            "date": None,
            "description": None,
            "document_type": "other",
            "confidence": 0,
            "error": f"Gemini API error: {str(e)}"
        }


def extract_from_image_with_gemini_vision(image_bytes: bytes, filename: str) -> Dict[str, any]:
    """
    Use Gemini Vision to extract text and structured data directly from image.
    This is an alternative to Google Vision OCR + Gemini Pro.
    
    Args:
        image_bytes: Raw image bytes
        filename: Original filename
        
    Returns:
        Dictionary with OCR text and extracted structured data
    """
    if not GEMINI_API_KEY:
        return {
            "ocr_text": "Mock OCR text",
            "vendor": "חנות לדוגמה",
            "amount": 123.45,
            "currency": "ILS",
            "date": "15/09/2024",
            "description": "רכישה",
            "document_type": "receipt",
            "confidence": 50,
            "error": "GEMINI_API_KEY not configured"
        }
    
    try:
        # Initialize Gemini Vision model
        model = genai.GenerativeModel('gemini-flash-latest')
        
        # Import PIL Image
        from PIL import Image
        import io
        
        # Convert bytes to PIL Image
        image = Image.open(io.BytesIO(image_bytes))
        
        # Create prompt
        prompt = """Analyze this receipt/invoice image and extract the following information as JSON:

{{
  "ocr_text": "full text extracted from the image",
  "vendor": "business/merchant name",
  "amount": total amount (number),
  "currency": "ILS/USD/EUR",
  "date": "DD/MM/YYYY",
  "description": "brief description",
  "document_type": "receipt/invoice/other",
  "confidence": confidence level 0-100
}}

Extract ALL visible text in ocr_text field. For Hebrew text, keep it in Hebrew.
The document type is likely a receipt or invoice. Focus on the total amount (סה"כ/Total).
Return ONLY valid JSON."""

        # Generate response with image
        response = model.generate_content([prompt, image])
        response_text = response.text.strip()
        
        # Clean markdown
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0].strip()
        elif '```' in response_text:
            response_text = response_text.split('```')[1].split('```')[0].strip()
        
        # Parse JSON
        try:
            data = json.loads(response_text)
            return {
                "ocr_text": data.get("ocr_text", ""),
                "vendor": data.get("vendor"),
                "amount": data.get("amount"),
                "currency": data.get("currency", "ILS"),
                "date": data.get("date"),
                "description": data.get("description"),
                "document_type": data.get("document_type", "other"),
                "confidence": data.get("confidence", 70),
                "error": None
            }
        except json.JSONDecodeError:
            return {
                "ocr_text": response_text,
                "vendor": None,
                "amount": None,
                "currency": "ILS",
                "date": None,
                "description": None,
                "document_type": "other",
                "confidence": 0,
                "error": "Failed to parse Gemini Vision response"
            }
    
    except Exception as e:
        return {
            "ocr_text": None,
            "vendor": None,
            "amount": None,
            "currency": "ILS",
            "date": None,
            "description": None,
            "document_type": "other",
            "confidence": 0,
            "error": f"Gemini Vision error: {str(e)}"
        }





