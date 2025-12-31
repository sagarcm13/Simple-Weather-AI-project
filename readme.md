# AI Chatbot Project

A lightweight chatbot that uses the Gemini API for conversational responses. When a user asks about the weather, the bot calls a configured Weather API to fetch current conditions and includes that data in the reply.

## Overview
This repository contains the chatbot code and utilities to integrate with:
- Gemini (for general conversation and responses)
- A Weather API (e.g., OpenWeatherMap) — used only when the user asks about weather

## Required configuration
Before running, set the following environment variables with your API keys:
- GEMINI_API_KEY — your Gemini API key
- WEATHER_API_KEY — your Weather API key

Optionally set WEATHER_API_URL if your weather provider requires a custom endpoint.

Example (Linux/macOS):
export GEMINI_API_KEY="your_gemini_key"
export WEATHER_API_KEY="your_weather_key"

## Installation
1. Clone the repo:
   git clone https://github.com/sagarcm13/Simple-Weather-AI-project
2. Install dependencies (Python project):
   pip install -r requirements.txt
3. Configure the required environment variables (see above).

## Usage
- Start the chatbot (example): python main.py or python3 main.py depending on OS and make sure ur in correct path
- Chat with the bot; if you ask about the weather, the bot will call the configured Weather API and include live data in its response.

## Notes
- This project is not a training pipeline; it is a runtime chatbot that forwards prompts to Gemini and conditionally calls a Weather API.
- Make sure your API keys are kept secret and not committed to the repository.

## Contributing
Contributions welcome. Open issues or submit PRs with clear descriptions and tests.
