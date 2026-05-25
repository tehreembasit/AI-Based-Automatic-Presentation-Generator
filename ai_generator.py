import google.generativeai as genai
from config import GEMINI_API_KEY

# Configure API key
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")

def generate_slide_content(title, num_slides):
    prompt = f"""You are an expert content creator. Generate a PowerPoint presentation titled "{title}" with {num_slides} slides.
Each slide should have:
- A meaningful topic title (no "Slide X" prefix).
- 2 to 4 informative bullet points related to the slide topic and the main title.

Format the response exactly like this:

Slide Title
- Bullet point 1
- Bullet point 2
- Bullet point 3

No extra text or numbering. Separate each slide with a blank line.
"""

    response = model.generate_content(prompt)

    if not hasattr(response, "text"):
        return [f"{title} Slide {i+1}\n- AI failed to generate content." for i in range(num_slides)]

    raw_slides = response.text.strip().split("\n\n")
    slides = []

    for block in raw_slides:
        lines = block.strip().split("\n")
        if len(lines) < 2:
            continue  # Skip slide if no bullet points
        slide_title = lines[0].strip()
        bullets = [line.strip() for line in lines[1:] if line.strip().startswith("-")]
        if not bullets:
            continue  # Skip slide if no valid bullets

        slide_text = slide_title + "\n" + "\n".join(bullets)
        slides.append(slide_text)

    # Ensure exactly num_slides
    while len(slides) < num_slides:
        slides.append(f"{title} - Additional Slide\n- Placeholder content.")

    return slides[:num_slides]
