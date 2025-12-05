# ai-agent

A lightweight AI code editor powered by Google Gemini's free tier. This agent has controlled access to modify only the internal calculator and functions folder.

## Features

- Integration with Google Gemini API
- Scoped file system access for safe code modifications
- Command-line interface for quick interactions

## Prerequisites

- Python 3.8 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- Google Gemini API key

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd ai-agent
```

### 2. Create and activate a virtual environment

```bash
uv venv
source .venv/bin/activate  # On Windows, use: .venv\Scripts\activate
```

### 3. Install dependencies

```bash
uv add google-genai==1.12.1
uv add python-dotenv==1.1.0
```

### 4. Configure your API key

Create a `.env` file in the root directory:

```bash
GEMINI_API_KEY=your_api_key_here
```

**Getting your API key:**
1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Click "Create API Key"
3. Copy your key and paste it into the `.env` file

For detailed instructions, see the [official documentation](https://ai.google.dev/gemini-api/docs/api-key).

## Usage

Run the agent with your message:

```bash
uv run main.py "Your message here"
```

**Example:**
```bash
uv run main.py "Create a function to calculate factorial"
```