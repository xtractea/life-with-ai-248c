# Spontaneity, now with a recurring invite.
import os

request = "I asked my AI to remind me to be spontaneous"
punchline = "now every Tuesday at 3 p.m. I receive a calendar invite to have fun"
one_liner = f"{request}, so {punchline}."

def schedule_fun(text: str, cap: int = 140) -> None:
    if len(text) > cap:
        raise ValueError(f"invite text {len(text)} chars over cap {cap}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(text + "\n")


if __name__ == "__main__":
    schedule_fun(one_liner)
