import random

quotes = [
    ("Discipline beats motivation.", "Unknown"),
    ("Small steps lead to big results.", "Unknown"),
    ("Consistency is the key to success.", "Unknown"),
    ("A better you is always in progress.", "Unknown"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
]

def get_quote(last=None):
    quote = random.choice(quotes)
    while quote == last and len(quotes) > 1:
        quote = random.choice(quotes)
    return quote

last_quote = None

while True:
    last_quote = get_quote(last_quote)
    text, author = last_quote
    print(f'\n"{text}"')
    print(f"- {author}")

    if input("\nAnother quote? (y/n): ").lower() != "y":
        print("Keep learning, keep building!")
        break