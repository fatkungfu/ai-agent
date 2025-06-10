# AI-Powered Calculator Assistant

An intelligent calculator application that combines a command-line calculator with an AI assistant powered by Google's Gemini API. The project demonstrates the integration of traditional calculator functionality with modern AI capabilities.

## Features

- Basic arithmetic operations (addition, subtraction, multiplication, division)
- Pretty-printed results in ASCII box format
- AI assistant to help understand and modify the codebase
- Support for complex mathematical expressions with operator precedence
- Comprehensive test suite

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd ai-agent
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

## Usage

### Calculator

Run the calculator with a mathematical expression:
```bash
python calculator/main.py "3 + 5 * 2"
```

Example output:
```
┌────────────────┐
│  3 + 5 * 2    │
│                │
│  =            │
│                │
│  13           │
└────────────────┘
```

### AI Assistant

Use the AI assistant to ask questions about the codebase:
```bash
python main.py "how does the calculator render results to the console?"
```

Add `--verbose` flag for detailed output:
```bash
python main.py "explain how operator precedence works" --verbose
```

## Testing

Run the test suite:
```bash
python calculator/tests.py
```

## Project Structure

- `calculator/` - Core calculator application
  - `pkg/` - Calculator implementation modules
    - `calculator.py` - Core calculation logic
    - `render.py` - Output rendering
  - `main.py` - CLI interface
  - `tests.py` - Unit tests
- `functions/` - AI assistant helper functions
- `main.py` - AI assistant entry point

## License

[Your chosen license]

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.