import os

def fix_env_encoding(file_path):
    try:
        # Try reading as UTF-16
        with open(file_path, 'rb') as f:
            content = f.read()
        
        # Check for BOM or null bytes
        if b'\xff\xfe' in content[:2] or b'\xfe\xff' in content[:2] or b'\x00' in content:
            print(f"Detected potential encoding issue in {file_path}")
            # Try to decode from UTF-16
            try:
                decoded = content.decode('utf-16')
            except UnicodeDecodeError:
                # If that fails, try to just strip null bytes from whatever it is
                decoded = content.replace(b'\x00', b'').decode('utf-8', errors='ignore')
            
            # Write back as UTF-8
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(decoded)
            print(f"Fixed {file_path} encoding to UTF-8")
        else:
            print(f"File {file_path} seems to be in a compatible encoding.")
    except Exception as e:
        print(f"Error fixing {file_path}: {e}")

if __name__ == "__main__":
    fix_env_encoding('.env')
