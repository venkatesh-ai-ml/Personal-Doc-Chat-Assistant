import subprocess
import os
import sys
from core.pipeline import process_documents

# Set stdout to UTF-8 to handle emojis on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')


def main():
    print("🔄 Processing documents...", flush=True)
    process_documents()
    print("✅ Documents processed successfully!", flush=True)

    print("🚀 Launching Flask app...", flush=True)
    subprocess.run(["python", "flask_app.py"])


if __name__ == "__main__":
    main()