from pathlib import Path
import re


CHAT_FILE = Path(__file__).with_name("chat.txt")


def read_messages():
    with CHAT_FILE.open("r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def count_senders(lines):
    senders = {}
    for line in lines:
        parts = line.split(" - ", 1)
        if len(parts) < 2:
            continue
        sender = parts[1].split(":", 1)[0].strip()
        if sender:
            senders[sender] = senders.get(sender, 0) + 1
    return senders


def top_words(lines):
    words = {}
    for line in lines:
        parts = line.split(" - ", 1)
        if len(parts) < 2:
            continue
        message_parts = parts[1].split(":", 1)
        if len(message_parts) < 2:
            continue

        cleaned_message = re.sub(r"[^\w\s]", "", message_parts[1].lower())
        for word in cleaned_message.split():
            words[word] = words.get(word, 0) + 1
    return words


def sortmax(wordcount, limit=5):
    return sorted(wordcount.items(), key=lambda item: (-item[1], item[0]))[:limit]


def mostusedhour(lines):
    hours = {}
    for line in lines:
        time_part = line.split(" - ", 1)[0].strip()
        if "," not in time_part:
            continue

        time_text = time_part.split(",", 1)[1].strip()
        match = re.search(r"(\d{1,2}):\d{2}\s*(am|pm)?", time_text, re.I)
        if not match:
            continue

        hour = int(match.group(1))
        period = (match.group(2) or "").upper()
        hour_label = f"{hour:02d}:00"
        if period:
            hour_label += f" {period}"
        hours[hour_label] = hours.get(hour_label, 0) + 1
    return hours


def print_rankings(title, rankings):
    print(f"\n{title}")
    print("-" * 40)
    if not rankings:
        print("No data available.")
        return

    max_count = max(count for _, count in rankings)
    for rank, (name, count) in enumerate(rankings, start=1):
        bar_length = max(1, round(count / max_count * 20)) if max_count else 0
        bar = "#" * bar_length
        print(f"{rank:>2}. {name:<22} {count:>3}  {bar}")


def main():
    try:
        lines = read_messages()
    except FileNotFoundError:
        print(f"Chat file not found: {CHAT_FILE}")
        return

    sender_counts = count_senders(lines)
    word_counts = top_words(lines)
    hour_counts = mostusedhour(lines)

    top_senders = sorted(sender_counts.items(), key=lambda item: (-item[1], item[0]))
    top_hours = sorted(hour_counts.items(), key=lambda item: (-item[1], item[0]))

    print("=" * 40)
    print("CHAT ANALYSIS")
    print("=" * 40)
    print(f"Source: {CHAT_FILE.name}")
    print(f"Total messages: {len(lines)}")

    print_rankings("TOP SENDERS", top_senders)
    print_rankings("TOP WORDS", sortmax(word_counts))
    print_rankings("MOST ACTIVE HOURS", top_hours)


if __name__ == "__main__":
    main()

            