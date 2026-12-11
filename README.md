# First Tool-Using AI

A lightweight Python application demonstrating **Gemini Function Calling (Tool Use)** with automated execution via **GitHub Actions**. Instead of guessing prices, the Gemini model calls a custom Python tool to fetch real-time product pricing from `products.json`.

## Project Structure

- `app.py` – Main Python script using the `google-genai` SDK and function calling.
- `products.json` – Local JSON data store containing product names and prices.
- `.github/workflows/run.yml` – GitHub Actions workflow to install dependencies and run the script automatically on push.

## How It Works

1. The user prompt (`"How much does a keyboard cost?"`) is sent to `gemini-2.5-flash` along with the `get_product_price` function as a tool.
2. Gemini recognizes the need for external data, invokes `get_product_price("keyboard")`, and reads the value from `products.json`.
3. The model returns the verified response (`A keyboard costs ₹1500.`).

## Setup & Execution

1. **Store API Key Securely**
   - Go to **Settings → Secrets and variables → Actions** in this repository.
   - Add a new repository secret named `GEMINI_API_KEY` with your Google AI Studio API key.

2. **Run via GitHub Actions**
   - Push any change to the `main` branch or trigger the **Run AI Script** workflow manually from the **Actions** tab.
   - View the live output under the **`Run python app.py`** step.
