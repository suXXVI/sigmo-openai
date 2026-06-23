# Sigmo OpenAI API Course

Starter repository for the **Sigmo AI Engineer** course. Each lesson builds on this project as you learn to work with the OpenAI API.

## Setup

### 1. Get an OpenAI API Key

- Go to [platform.openai.com](https://platform.openai.com/)
- Sign up or log in
- Navigate to **API Keys** and create a new secret key
- Copy the key — you won't be able to see it again!

### 2. Clone and Install

```bash
git clone https://github.com/YOUR_USERNAME/sigmo-openai
cd sigmo-openai
pip install openai python-dotenv
```

### 3. Set Up Your API Key

Copy the example environment file and add your key:

```bash
cp .env.example .env
```

Open `.env` and replace `your-api-key-here` with your actual API key:

```
OPENAI_API_KEY=sk-...
```

> ⚠️ Never commit your `.env` file or share your API key. It's already in `.gitignore` to keep it safe.

### 4. Run the Script

```bash
python3 main.py
```

## Project Structure

```
sigmo-openai/
├── main.py          # Main script — add your prompt here
├── .env.example     # Example environment variables
├── .env             # Your actual API key (never commit this!)
├── .gitignore       # Keeps .env out of version control
└── README.md        # You are here
```

## Course

This repository is part of the **Sigmo AI Engineer** course. Follow along at [sigmo.com](https://sigmo.com).
