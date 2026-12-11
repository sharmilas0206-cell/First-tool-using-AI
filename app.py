import json
import os
from google import genai
from google.genai import types


def get_product_price(product_name: str) -> str:
    """Returns the price of a product from products.json."""
    with open("products.json", "r", encoding="utf-8") as f:
        products = json.load(f)

    key = product_name.strip().lower()
    if key in products:
        return f"The price of {key} is ₹{products[key]}."
    return f"Sorry, {product_name} was not found."


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set.")

    client = genai.Client(api_key=api_key)
    prompt = "How much does a keyboard cost?"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[get_product_price],
        ),
    )

    print(f"User: {prompt}")
    print(f"AI Response: {response.text}")


if __name__ == "__main__":
    main()
