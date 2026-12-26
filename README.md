# Film Lister

A simple command-line (CLI) application in Python for managing a personal collection of films and TV series with ratings. Data is stored locally in a JSON file.

## Features

- Add new entries (films and TV series)
- Delete entries by title
- View all saved records
- Input validation for duration (hours and minutes) and year
- Local JSON storage (no database required)
- Export collection to `.xlsx` (separate sheets for films and series)

## Tech Stack

- Python 3.10+ (uses `match/case`)
- Standard library (`json`) for storage
- `openpyxl` for Excel (`.xlsx`) export

## Getting Started

### Prerequisites

Make sure you have Python 3.10 or newer installed:

    python --version

### Installation & Run

1. Clone the repository:

       git clone https://github.com/Mephisto9364/film-lister.git
       cd film-lister

2. Install dependencies:

       pip install -r requirements.txt

3. Run the app:

       python main.py

The `library.json` file is created automatically on the first added record. It is ignored by git (see `.gitignore`), so your personal data stays local.

## Data Format

Each record is stored as a JSON object in `library.json`. Example:

    [
      {
        "type": "Film",
        "name": "Inception",
        "duration": {
          "hour": 2,
          "minute": 28
        },
        "author": "Christopher Nolan",
        "rating": "9/10",
        "year": 2010,
        "description": null
      }
    ]

## Excel Export

The app can export your collection to an `.xlsx` file with two sheets:

- **Films** — name, duration, author, rating, year, description
- **Series** — same fields plus seasons and episodes

Generated `.xlsx` files are ignored by git (see `.gitignore`).