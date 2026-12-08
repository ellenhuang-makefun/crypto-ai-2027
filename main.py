import os


def entry_text():
    parts = []
    parts.append("By December 2027, an insurer ")
    parts.append("will pay its first $10 million claim ")
    parts.append("for an AI agent's bad on-chain trade, ")
    parts.append("then require every insured agent wallet ")
    parts.append("over $100,000 to post a slashable bond.")
    return "".join(parts)


def main():
    text = entry_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
