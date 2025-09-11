# Pyhron Script to run AI model to convert Image to test
#write me Script to use AI model to convert to text info
# Python Script to run AI model to convert Image to text

from PIL import Image
import pytesseract

def image_to_text(image_path):
    """
    Converts an image to text using pytesseract OCR.
    """
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)
    return text

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python Python_scritp_to_use_model <image_path>")
        sys.exit(1)
    image_path = sys.argv[1]
    result = image_to_text(image_path)
    print("Extracted Text:\n", result)