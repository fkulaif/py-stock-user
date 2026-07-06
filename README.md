# Food Market Inventory Checker

A lightweight, terminal-based inventory lookup tool designed for food market staff. This Python application uses a PIN-protected authentication system to allow authorized users to check the availability of specific produce items against a local database file.

## Features

- **PIN Authentication:** Access control using a dictionary-based PIN verification system.
- **Inventory Search:** File-based lookup against `db-file.txt` to confirm item availability.
- **Access Control:** Unauthorized attempts display a list of authorized personnel.

## Prerequisites

- Python 3.x
- The `db-file.txt` file in the same directory as `stock.py` (included in this repo).

## Setup

1. **Clone the repository:**

   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   ```

   Prepare your database:
Ensure you have a file named sample.txt in the project root. Each item should be listed on a new line:

   Edit `db-file.txt` so each fruit appears on its own line:

Bash
python <your-script-name>.py
Usage
Authentication: When prompted, enter your authorized PIN.

## Usage

1. **Authentication:** Enter your authorized PIN when prompted.
2. **Lookup:** If the PIN is valid, type the name of the fruit you want to check.
3. **Result:** The system confirms whether the item is in stock or returns a not-found message.

## License

MIT License — Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.