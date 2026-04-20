import os
from datetime import datetime

def export_chat_txt(chat_history, folder="exports"):
    os.makedirs(folder, exist_ok=True)

    filename = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    file_path = os.path.join(folder, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        for message in chat_history:
            role = message["role"].capitalize()
            content = message["content"]
            f.write(f"{role}: {content}\n\n")

    return file_path


def export_chat_markdown(chat_history, folder="exports"):
    os.makedirs(folder, exist_ok=True)

    filename = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    file_path = os.path.join(folder, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        for message in chat_history:
            role = message["role"]
            content = message["content"]

            if role == "user":
                f.write(f"## 👤 User\n{content}\n\n")
            else:
                f.write(f"## 🤖 Assistant\n{content}\n\n")

    return file_path