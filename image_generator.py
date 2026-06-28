import os
from huggingface_hub import InferenceClient
from PIL import Image

# Supported aspect ratios as per project blueprint
ASPECT_RATIOS = {
    "1:1":  (1024, 1024),
    "16:9": (1344, 768),
    "9:16": (768, 1344),
}

def generate_image(
    prompt: str,
    aspect_ratio: str = "1:1",
    output_path: str = "output.png"
):
    """
    Sends a prompt to FLUX.1-schnell and saves the image locally.
    
    Args:
        prompt: Text description of the image
        aspect_ratio: "1:1", "16:9", or "9:16"
        output_path: Where to save the image
    """

    # Validate aspect ratio
    if aspect_ratio not in ASPECT_RATIOS:
        print(f"Invalid aspect ratio: {aspect_ratio}")
        print(f"Available options: {list(ASPECT_RATIOS.keys())}")
        return None

    width, height = ASPECT_RATIOS[aspect_ratio]

    print(f"Generating image...")
    print(f"Prompt: {prompt}")
    print(f"Aspect Ratio: {aspect_ratio} ({width}x{height})")

    client = InferenceClient(
        provider="nscale",
        api_key=os.environ["HF_API_KEY"],
    )

    image: Image.Image = client.text_to_image(
        prompt,
        model="black-forest-labs/FLUX.1-schnell",
        width=width,
        height=height,
    )

    image.save(output_path)
    print(f"Image saved to: {output_path}")

    return output_path