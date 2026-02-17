# 📖 Dictionary CLI

English dictionary with definitions, synonyms, and examples.

## Features

- Word definitions
- Synonyms and antonyms
- Example sentences
- Pronunciation (IPA)
- Word of the day

## Installation

```bash
git clone https://github.com/username/dictionary-cli.git
cd dictionary-cli
pip install -r requirements.txt
```

## Usage

```bash
# Define a word
python dict.py hello

# Synonyms only
python dict.py happy --synonyms

# Antonyms only
python dict.py big --antonyms

# Examples only
python dict.py love --examples

# Word of the day
python dict.py --random

# JSON output
python dict.py word --json
```

## Options

```
--synonyms   Show synonyms
--antonyms   Show antonyms
--examples   Show examples
--json       JSON output
--random     Random word
```
