# Local LLM Chat Interfaces

This project provides two simple, web-based chat interfaces for interacting with Large Language Models (LLMs) locally. It leverages Gradio for the UI and supports two different backends: GPT4All and Ollama.

## Features

- **GPT4All Integration (`app.py`)**: Run quantized models (like Meta-Llama-3-8B) efficiently on your CPU.
- **Ollama Integration (`run.py`)**: Connect to a local Ollama instance to chat with models like Llama 3.
- **Web Interface**: Clean and easy-to-use chat interface built with Gradio.
- **Docker Support**: Includes a Dockerfile for containerizing the GPT4All application.

## Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com/) (required only for `run.py`)

## Installation

1.  Clone the repository (if applicable) or navigate to the project directory.

2.  Install the required Python packages:

    ```bash
    pip install gpt4all gradio ollama
    ```

## Usage

### Option 1: Using GPT4All (CPU Optimized)

This version runs the `Meta-Llama-3-8B-Instruct.Q4_0.gguf` model directly.

1.  Run the application:
    ```bash
    python app.py
    ```
2.  Open the URL provided in the terminal (usually `http://127.0.0.1:7860`) to start chatting.

    *Note: The model will be downloaded automatically on the first run if it's not present.*

### Option 2: Using Ollama

This version connects to a running Ollama instance.

1.  Ensure Ollama is installed and running.
2.  Pull the Llama 3 model:
    ```bash
    ollama pull llama3
    ```
3.  Run the application:
    ```bash
    python run.py
    ```
4.  Open the URL provided in the terminal to start chatting.

## Docker

You can also run the GPT4All version (`app.py`) using Docker.

1.  **Build the image:**
    ```bash
    docker build -t local-llm-chat .
    ```

2.  **Run the container:**
    ```bash
    docker run -p 7860:7860 local-llm-chat
    ```

3.  Access the application at `http://localhost:7860`.
