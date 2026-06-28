# Available style presets
STYLES = {
    "realistic": "highly detailed, professional photography, sharp focus, vibrant colors, 8k resolution",
    "cyberpunk": "cyberpunk style, neon lights, futuristic, dark atmosphere, blade runner aesthetic",
    "minimalist": "minimalist style, clean lines, simple composition, soft colors, elegant",
    "anime":     "anime style, detailed illustration, vivid colors, studio ghibli aesthetic",
}

def build_prompt(user_prompt: str, style: str = "realistic") -> str:
    """
    Enhances a simple user prompt with a style preset.

    Args:
        user_prompt: The basic description from the user
        style: One of the available style keys

    Returns:
        Enhanced prompt string
    """
    if style not in STYLES:
        print(f"Unknown style '{style}', using 'realistic' instead.")
        style = "realistic"

    enhanced = f"{user_prompt}, {STYLES[style]}"
    print(f"Style applied: {style}")
    print(f"Enhanced prompt: {enhanced}")
    return enhanced