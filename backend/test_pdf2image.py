import pdf2image
import os

# Try to find the PDF
pdf_paths = [
    'paz_reciept.pdf',
    '../sample_data/paz_reciept.pdf',
    'C:/Users/USER1/Documents/DiscountHackathon/sample_data/paz_reciept.pdf'
]

pdf_path = None
for path in pdf_paths:
    if os.path.exists(path):
        pdf_path = path
        break

if not pdf_path:
    print('PDF file not found in expected locations')
    print('Looking for PDFs in current directory:')
    for f in os.listdir('.'):
        if f.endswith('.pdf'):
            print(f'  Found: {f}')
            pdf_path = f
            break

if pdf_path:
    print(f'Testing PDF: {pdf_path}')
    with open(pdf_path, 'rb') as f:
        pdf_bytes = f.read()
    
    print(f'PDF size: {len(pdf_bytes)} bytes')
    
    try:
        images = pdf2image.convert_from_bytes(pdf_bytes)
        print(f'Successfully converted to {len(images)} images')
        for i, img in enumerate(images):
            print(f'Page {i+1}: {img.size} pixels')
    except Exception as e:
        print(f'Error converting PDF: {e}')
        import traceback
        traceback.print_exc()
else:
    print('No PDF file found to test')
