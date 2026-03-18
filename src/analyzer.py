import os
import json
import time
from openai import OpenAI
from config.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE


def build_user_prompt(item, focus=""):
    return USER_PROMPT_TEMPLATE.format(
        focus=focus if focus else "none",
        date=item.get("date", ""),
        headline=item.get("headline", ""),
        source=item.get("source", ""),
        summary=item.get("summary", "")
    )


def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set in environment variables.")

    return OpenAI(api_key=api_key)


def clean_json_text(text):
    text = text.strip()

    if text.startswith("```json"):
        text = text[len("```json"):].strip()
    elif text.startswith("```"):
        text = text[len("```"):].strip()

    if text.endswith("```"):
        text = text[:-3].strip()

    return text


def parse_llm_json_response(text):
    cleaned_text = clean_json_text(text)
    return json.loads(cleaned_text)


def normalize_list_field(value):
    if isinstance(value, list):
        return value

    if isinstance(value, str):
        value = value.strip()

        if not value:
            return []

        return [value]

    return []


def validate_analysis_output(data):
    required_keys = [
        "date",
        "headline",
        "source",
        "summary",
        "event_type",
        "region",
        "affected_sectors",
        "affected_assets",
        "market_direction",
        "short_term_impact",
        "medium_term_impact",
        "is_priced_in",
        "priced_in_reason",
        "confidence",
        "reasoning",
        "key_risks",
        "what_to_watch"
    ]

    for key in required_keys:
        if key not in data:
            data[key] = ""

    data["affected_sectors"] = normalize_list_field(data["affected_sectors"])
    data["affected_assets"] = normalize_list_field(data["affected_assets"])
    data["key_risks"] = normalize_list_field(data["key_risks"])
    data["what_to_watch"] = normalize_list_field(data["what_to_watch"])

    return data


def analyze_one_item(item, focus="", model="gpt-4.1-mini", max_retries=3, retry_delay=2):
    for attempt in range(1, max_retries + 1):
        try:
            client = get_openai_client()
            user_prompt = build_user_prompt(item, focus)

            response = client.responses.create(
                model=model,
                input=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ]
            )

            raw_text = response.output_text
            parsed_output = parse_llm_json_response(raw_text)
            validated_output = validate_analysis_output(parsed_output)

            return validated_output

        except Exception as e:
            print(f"Attempt {attempt}/{max_retries} failed for: {item.get('headline', 'No headline')}")
            print(f"Error: {e}")

            if attempt < max_retries:
                time.sleep(retry_delay)
            else:
                raise


def analyze_items(items, focus="", model="gpt-4.1-mini"):
    analyzed_results = []

    for i, item in enumerate(items, start=1):
        try:
            result = analyze_one_item(item, focus=focus, model=model)
            analyzed_results.append(result)
            print(f"Analyzed item {i}/{len(items)}: {item.get('headline', 'No headline')}")
        except Exception as e:
            print(f"Failed to analyze item {i}/{len(items)}: {item.get('headline', 'No headline')}")
            print(f"Error: {e}")

    return analyzed_results