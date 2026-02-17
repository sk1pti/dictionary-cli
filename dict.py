#!/usr/bin/env python3
"""Dictionary CLI - English dictionary with definitions."""

import requests
import json
import random

API_BASE = "https://api.dictionaryapi.dev/api/v2/entries/en"

def get_word(word: str) -> dict:
    """Get word information from dictionary API."""
    try:
        resp = requests.get(f"{API_BASE}/{word}")
        if resp.status_code == 200:
            return resp.json()
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def format_result(data: dict, synonyms: bool = False, antonyms: bool = False,
                 examples: bool = False, json_output: bool = False):
    """Format dictionary result."""
    if json_output:
        print(json.dumps(data, indent=2))
        return
    
    word = data[0].get("word", "")
    phonetics = data[0].get("phonetic", "")
    
    print(f"\n📖 {word.upper()} {phonetics}")
    print("-" * 40)
    
    for meaning in data[0].get("meanings", []):
        part_of_speech = meaning.get("partOfSpeech", "")
        print(f"\n{part_of_speech}:")
        
        # Definitions
        for defn in meaning.get("definitions", [])[:3]:
            definition = defn.get("definition", "")
            print(f"  • {definition}")
            
            # Example
            if examples and defn.get("example"):
                print(f"     \"{defn['example']}\"")
            
            # Synonyms
            if synonyms:
                syns = defn.get("synonyms", [])
                if syns:
                    print(f"     Synonyms: {', '.join(syns[:5])}")
            
            # Antonyms
            if antonyms:
                ants = defn.get("antonyms", [])
                if ants:
                    print(f"     Antonyms: {', '.join(ants[:5])}")

def get_random_word() -> str:
    """Get a random word."""
    words = [
        "serendipity", "ephemeral", "obfuscate", "quixotic", " sesquipedalian",
        "labyrinthine", "perspicacious", "alacrity", "ebullient", "surreptitious",
        "panacea", "zeitgeist", "catharsis", "dichotomy", "paradigm"
    ]
    return random.choice(words)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Dictionary CLI")
    parser.add_argument("word", nargs="?", help="Word to define")
    parser.add_argument("--synonyms", action="store_true", help="Show synonyms")
    parser.add_argument("--antonyms", action="store_true", help="Show antonyms")
    parser.add_argument("--examples", "-e", action="store_true", help="Show examples")
    parser.add_argument("--json", action="store_true", help="JSON output")
    parser.add_argument("--random", action="store_true", help="Random word")
    
    args = parser.parse_args()
    
    if args.random:
        word = get_random_word()
        print(f"🎲 Random word: {word}")
        data = get_word(word)
    elif args.word:
        data = get_word(args.word)
    else:
        parser.print_help()
        return
    
    if data:
        format_result(data, args.synonyms, args.antonyms, args.examples, args.json)
    else:
        print(f"❌ Word not found: {args.word}")
