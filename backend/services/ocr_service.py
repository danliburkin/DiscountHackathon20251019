"""
OCR Service - Extract text from images and PDFs using Gemini Vision.
"""
import io
from typing import Dict
import pdf2image
from PIL import Image


def extract_text_from_pdf(file_content: bytes, filename: str) -> Dict[str, any]:
    """
    Extract text from PDF by converting to images and using Gemini Vision.
    
    Args:
        file_content: Raw bytes of the PDF file
        filename: Name of the file
        
    Returns:
        Dictionary with extracted text
    """
    try:
        # Import here to avoid circular dependency
        from services.gemini_service import extract_from_image_with_gemini_vision
        
        # Convert PDF to images
        images = pdf2image.convert_from_bytes(file_content)
        
        if not images:
            return {
                "text": None,
                "error": "Failed to convert PDF to images"
            }
        
        # For multi-page PDFs, combine all pages
        all_text = []
        all_data = []
        
        for i, image in enumerate(images):
            # Convert PIL Image to bytes
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format='PNG')
            img_bytes = img_byte_arr.getvalue()
            
            # Extract using Gemini Vision
            result = extract_from_image_with_gemini_vision(img_bytes, f"{filename}_page_{i+1}")
            
            if result.get("ocr_text"):
                all_text.append(f"[Page {i+1}]\n{result['ocr_text']}")
            
            # Store first page data as primary
            if i == 0:
                all_data = result
        
        # Combine all page texts
        combined_text = "\n\n".join(all_text) if all_text else None
        
        # Return first page's extracted data with combined OCR text
        if all_data:
            all_data['ocr_text'] = combined_text
            all_data['pages'] = len(images)
        else:
            all_data = {
                "text": combined_text,
                "pages": len(images),
                "error": "No data extracted"
            }
        
        return all_data
        
    except Exception as e:
        return {
            "text": None,
            "error": f"PDF processing error: {str(e)}"
        }


def get_file_type(filename: str) -> str:
    """
    Determine file type from extension.
    
    Args:
        filename: Name of the file
        
    Returns:
        File type: 'image', 'pdf', or 'unknown'
    """
    ext = filename.lower().split('.')[-1]
    
    image_extensions = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp']
    pdf_extensions = ['pdf']
    
    if ext in image_extensions:
        return 'image'
    elif ext in pdf_extensions:
        return 'pdf'
    else:
        return 'unknown'



