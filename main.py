import os

MESSAGE = 'I burned my thumb on a 400-degree sheet pan, so my fingerprint unlock now reads "unknown crispy stranger" and asks for a password.'


def main():
    if not (1 <= len(MESSAGE) <= 140) or "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must be 1-140 characters on one line")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(MESSAGE)


if __name__ == "__main__":
    main()
