# grader entrypoint
import os

TEXT = "I forgot to reply because my cat shoved a dead cicada into my Crocs and I had to spend three hours emotionally recovering."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    content = ''.join([TEXT, chr(10)])
    
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content validation")
    
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(f"Output: {path}, chars: {len(content)}")

if __name__ == "__main__":
    main()
