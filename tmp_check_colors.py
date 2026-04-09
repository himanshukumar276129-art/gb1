from PIL import Image

def get_transparency():
    img = Image.open('static/img/logo.jpg').convert('RGBA')
    pix = img.load()
    width, height = img.size
    
    # Sample a few pixels at the top-left to find the checkerboard colors
    c1 = pix[0, 0]
    c2 = pix[16, 0] # Assuming square size is 16 or similar
    print(f"Color 1: {c1}")
    print(f"Color 2: {c2}")

if __name__ == "__main__":
    get_transparency()
