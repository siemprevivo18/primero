from typing import Generator, List, Dict, Any
import google.generativeai as genai


def configure(api_key: str) -> None:
    genai.configure(api_key=api_key)


def get_model(name: str, temperature: float, top_p: float):
    return genai.GenerativeModel(
        model_name=name,
        generation_config={
            "temperature": float(temperature),
            "top_p": float(top_p),
        },
        safety_settings=None,
    )


def stream_chat(
    model_name: str,
    api_key: str,
    system_prompt: str,
    history: List[Dict[str, Any]],
    user_message: str,
    temperature: float,
    top_p: float,
) -> Generator[str, None, None]:
    configure(api_key)
    model = get_model(model_name, temperature=temperature, top_p=top_p)

    # Gemini expects a list of content parts; we will convert simple strings.
    # We'll include system prompt as the first message if provided.
    contents: List[Dict[str, Any]] = []
    if system_prompt:
        contents.append({"role": "user", "parts": [{"text": system_prompt}]})

    for msg in history:
        role = "model" if msg.get("role") == "assistant" else "user"
        contents.append({"role": role, "parts": [{"text": msg.get("content", "")}]} )

    contents.append({"role": "user", "parts": [{"text": user_message}]})

    # Stream tokens
    try:
        response = model.generate_content(contents, stream=True)
        for event in response:
            # event could be a chunk containing text
            if getattr(event, "text", None):
                yield event.text
    except Exception as e:
        yield f"\n\n[Error] {e}"
