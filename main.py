from dotenv import load_dotenv
load_dotenv()

from image_generator import generate_image
from prompt_builder import build_prompt, STYLES

if __name__ == "__main__":

    print("=" * 40)
    print("Image Generation Studio")
    print("=" * 40)

    # Get user input
    user_prompt = input("\n[?] Enter your prompt: ")

    print(f"\n[?] Available styles: {list(STYLES.keys())}")
    style = input("[?] Choose a style: ")

    print(f"\n[?] Available ratios: 1:1 | 16:9 | 9:16")
    ratio = input("[?] Choose aspect ratio: ")

    output_file = input("\n[?] Output filename (e.g. my_image.png): ")

    # Build and generate
    print()
    enhanced_prompt = build_prompt(user_prompt, style=style)
    generate_image(enhanced_prompt, aspect_ratio=ratio, output_path=output_file)

    print("\n Done!")