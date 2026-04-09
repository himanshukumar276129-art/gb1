import cv2
import numpy as np
from PIL import Image, ImageEnhance
import os
import base64
import io

class ImageEnhancer:
    """
    A comprehensive image enhancement class using both OpenCV and Pillow libraries.
    Now supports base64 strings for seamless web integration.
    """
    
    @staticmethod
    def enhance_base64_image(base64_string):
        """
        Enhances an image from a base64 string and returns the enhanced image as base64 string.
        """
        try:
            # Decode base64
            if "," in base64_string:
                header, base64_data = base64_string.split(",", 1)
            else:
                header, base64_data = "data:image/jpeg;base64", base64_string
                
            img_bytes = base64.b64decode(base64_data)
            nparr = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if img is None:
                return None

            # 1. Denoising
            denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)
            
            # 2. Detail Enhancement (Sharpness)
            detail_enhanced = cv2.detailEnhance(denoised, sigma_s=10, sigma_r=0.15)

            # 3. CLAHE (Adaptive Histogram Equalization for contrast)
            lab = cv2.cvtColor(detail_enhanced, cv2.COLOR_BGR2LAB)
            l, a, b = cv2.split(lab)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            cl = clahe.apply(l)
            limg = cv2.merge((cl, a, b))
            final_cv = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)

            # 4. Pillow Adjustments (Vibrancy and Final Sharpness)
            color_converted = cv2.cvtColor(final_cv, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(color_converted)
            
            # Apply subtle enhancements
            pil_img = ImageEnhance.Sharpness(pil_img).enhance(1.6)
            pil_img = ImageEnhance.Color(pil_img).enhance(1.2)
            pil_img = ImageEnhance.Contrast(pil_img).enhance(1.1)

            # Encode back to base64
            buffered = io.BytesIO()
            pil_img.save(buffered, format="JPEG", quality=95)
            img_str = base64.b64encode(buffered.getvalue()).decode()
            
            return f"{header},{img_str}"
            
        except Exception as e:
            print(f"Base64 Enhance Error: {e}")
            return None

    @staticmethod
    def enhance_image_file(image_path, output_path=None):
        """
        Enhances a local image file and saves the result.
        """
        if not os.path.exists(image_path):
            print(f"Error: File {image_path} not found.")
            return None
            
        img = cv2.imread(image_path)
        if img is None:
            return None

        # Re-using the core logic
        denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)
        detail_enhanced = cv2.detailEnhance(denoised, sigma_s=10, sigma_r=0.15)
        lab = cv2.cvtColor(detail_enhanced, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        cl = clahe.apply(l)
        limg = cv2.merge((cl, a, b))
        final_cv = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
        color_converted = cv2.cvtColor(final_cv, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(color_converted)
        pil_img = ImageEnhance.Sharpness(pil_img).enhance(1.6)
        
        if output_path is None:
            base, ext = os.path.splitext(image_path)
            output_path = f"{base}_enhanced{ext}"
            
        pil_img.save(output_path, quality=95)
        print(f"Saved enhanced image to: {output_path}")
        return output_path

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        ImageEnhancer.enhance_image_file(sys.argv[1])
    else:
        print("Usage: python image_enhancer.py <image_path>")
