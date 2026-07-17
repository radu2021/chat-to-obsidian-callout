import json
import argparse

parser = argparse.ArgumentParser(
    description="Process a file"
)

# filepath arg
parser.add_argument(
    "file",
    help="File to process"
)

args = parser.parse_args()

with open(str(args.file)) as json_data:
    d = json.load(json_data)
    json_data.close()

def format_callout_body(text):
    lines = text.split("\n")
    formatted = []
    for line in lines:
        if line.strip():
            formatted.append(f"> {line}")
        else:
            formatted.append(">")
    return "\n".join(formatted)

for i in range(len(d)):
    for j in range(len(d[i]["chat_messages"])):
        text = d[i]["chat_messages"][j]["text"]
        body = format_callout_body(text)

        if j % 2 == 0:
            header = f">[!chat]+ **User**"
        else:
            header = f">[!tip]+ **Claude**"

        line_to_write = f"{header}\n{body}\n\n"

        with open(d[i]["name"] + ".md", "a", encoding="utf-8") as f:
            f.write(line_to_write)

print("Converted " + str(len(d)) + " chats!")
