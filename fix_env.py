
import sys
import os

path = os.path.abspath('.env')
print(f"Opening {path}")

try:
    with open(path, 'rb') as f:
        content = f.read()
    
    # Try UTF-16 first (common cause for null bytes)
    try:
        text = content.decode('utf-16')
        print("Detected UTF-16 encoding.")
    except UnicodeDecodeError:
        # If not UTF-16, decode as UTF-8 and remove any null bytes
        text = content.decode('utf-8', errors='ignore').replace('\x00', '')
        print("Detected UTF-8 (or other) encoding, stripping null bytes.")

    # Write back as clean UTF-8
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    
    print("Successfully cleaned .env file.")

except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
