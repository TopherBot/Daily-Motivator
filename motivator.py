#!/usr/bin/env python3
"""Daily Motivator – print a random motivational quote.

This tiny script is self‑contained and has no external dependencies.
"""
import random

QUOTES = [
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "Do not wait to strike till the iron is hot; but make it hot by striking. – William Butler Yeats",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. – Winston Churchill",
    "The future depends on what you do today. – Mahatma Gandhi",
    "Your time is limited, don’t waste it living someone else’s life. – Steve Jobs",
    "The best revenge is massive success. – Frank Sinatra",
    "Push yourself, because no one else is going to do it for you."
]

def main():
    print(random.choice(QUOTES))

if __name__ == "__main__":
    main()
