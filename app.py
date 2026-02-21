import os
import time
from datetime import datetime
import gradio as gr
from openai import OpenAI
import base64
from io import BytesIO
from PIL import Image

# --- CONFIGURATION ---
API_URL = "http://127.0.0.1:8080/v1"
API_KEY = "sk-antigravity"
OUTPUT_DIR = "generated_images"

os.makedirs(OUTPUT_DIR, exist_ok=True)
client = OpenAI(base_url=API_URL, api_key=API_KEY)


def update_model_preview(quality, ratio):
    model_id = "gemini-3-pro-image"

    if quality == "2K (High)":
        model_id += "-2k"
    elif quality == "4K (Ultra)":
        model_id += "-4k"

    ratio_map = {
        "Square (1:1)": "-1x1",
        "Landscape (16:9)": "-16x9",
        "Portrait (9:16)": "-9x16",
        "Classic (4:3)": "-4x3",
        "Vertical (3:4)": "-3x4",
        "Cinematic (21:9)": "-21x9",
    }
    model_id += ratio_map.get(ratio, "-1x1")
    return model_id


def generate_image(prompt, quality, ratio):
    if not prompt:
        return None, "Error: Prompt is required", ""

    # Construct Model ID based on Antigravity capabilities
    model_id = "gemini-3-pro-image"

    if quality == "2K (High)":
        model_id += "-2k"
    elif quality == "4K (Ultra)":
        model_id += "-4k"

    ratio_map = {
        "Square (1:1)": "-1x1",
        "Landscape (16:9)": "-16x9",
        "Portrait (9:16)": "-9x16",
        "Classic (4:3)": "-4x3",
        "Vertical (3:4)": "-3x4",
        "Cinematic (21:9)": "-21x9",
    }
    model_id += ratio_map.get(ratio, "-1x1")

    status_msg = f"[*] Requesting model: {model_id}\n[*] Prompt: {prompt[:50]}..."
    print(status_msg)

    try:
        start_time = time.time()

        response = client.images.generate(
            model=model_id, prompt=prompt, n=1, response_format="b64_json"
        )

        duration = time.time() - start_time

        image_data = base64.b64decode(response.data[0].b64_json)
        image = Image.open(BytesIO(image_data))

        # Save to Disk
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_prompt = "".join(
            [c for c in prompt if c.isalnum() or c in (" ", "-", "_")]
        ).strip()[:30]
        filepath = os.path.join(OUTPUT_DIR, f"{timestamp}_{safe_prompt}.png")
        image.save(filepath)

        success_msg = (
            f"[+] Generation complete in {duration:.2f}s\n[+] Saved to: {filepath}"
        )
        print(success_msg)

        return image, status_msg + "\n" + success_msg, model_id

    except Exception as e:
        error_msg = f"[!] Error: {str(e)}"
        print(error_msg)
        return None, status_msg + "\n" + error_msg, model_id


# --- UI CONSTRUCTION (Gradio) ---
cyberpunk_theme = gr.themes.Monochrome(
    primary_hue="cyan",
    secondary_hue="purple",
    neutral_hue="slate",
    font=[
        gr.themes.GoogleFont("Space Mono"),
        "ui-sans-serif",
        "system-ui",
        "sans-serif",
    ],
    font_mono=[
        gr.themes.GoogleFont("Space Mono"),
        "ui-monospace",
        "Consolas",
        "monospace",
    ],
).set(
    body_background_fill="#050510",
    body_text_color="#E0E0FF",
    background_fill_primary="rgba(15, 15, 25, 0.85)",
    background_fill_secondary="#0a0a16",
    border_color_primary="#7B61FF",
    border_color_accent="#00FFFF",
    block_background_fill="rgba(5, 5, 16, 0.9)",
    block_border_width="1px",
    block_label_text_color="#00FFFF",
    button_primary_background_fill="transparent",
    button_primary_border_color="#00FFFF",
    button_primary_text_color="#00FFFF",
    button_primary_background_fill_hover="#00FFFF",
    button_primary_text_color_hover="#050510",
)

css = """
h1 { font-family: 'Syncopate', sans-serif !important; color: #ffd43b !important; text-shadow: 0 0 10px rgba(255, 212, 59, 0.4); text-transform: uppercase; margin-bottom: 0 !important; }
.gradio-container { background-image: linear-gradient(rgba(123, 97, 255, 0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(123, 97, 255, 0.05) 1px, transparent 1px); background-size: 30px 30px; }
button.primary { box-shadow: 0 0 10px rgba(0, 255, 255, 0.1); border-width: 2px !important; letter-spacing: 2px; text-transform: uppercase; font-weight: bold; }
button.primary:hover { box-shadow: 0 0 15px rgba(0, 255, 255, 0.5); }
.wrap.svelte-11ktyx8 { border-color: #7B61FF !important; }
textarea, input, select { transition: all 0.2s; background-color: rgba(5,5,16,0.5) !important;}
textarea:focus, input:focus, select:focus { box-shadow: 0 0 10px rgba(0, 255, 255, 0.4) !important; border-color: #00FFFF !important; }
#preview-box { border: 1px solid #00FFFF; box-shadow: inset 0 0 20px rgba(0,0,0,0.8); }
.sys-label { color: #FF00FF; font-size: 0.8rem; margin-top: -10px; display: block; font-family: monospace; }
"""

with gr.Blocks(title="Nano Banana Pro 🍌", theme=cyberpunk_theme, css=css) as demo:
    with gr.Row():
        gr.HTML(
            '<h1>🍌 Nano Banana <span style="color:#00FFFF; font-size:1rem; border:1px solid #00FFFF; padding:2px 8px; border-radius:2px;">PRO</span></h1><span class="sys-label">SYS.LOCAL // ANTIGRAVITY GATEWAY</span>'
        )

    with gr.Row():
        with gr.Column(scale=4):
            prompt_input = gr.Textbox(
                label="TARGET PROMPT",
                placeholder="[INPUT DETAILED DESCRIPTION HERE] e.g. Cyberpunk street, neon rain, 8k...",
                lines=4,
            )

            with gr.Row():
                quality_input = gr.Dropdown(
                    choices=["Standard (Speed)", "2K (High)", "4K (Ultra)"],
                    value="Standard (Speed)",
                    label="RESOLUTION (QUALITY)",
                )
                ratio_input = gr.Dropdown(
                    choices=[
                        "Square (1:1)",
                        "Landscape (16:9)",
                        "Portrait (9:16)",
                        "Classic (4:3)",
                        "Vertical (3:4)",
                        "Cinematic (21:9)",
                    ],
                    value="Square (1:1)",
                    label="ASPECT RATIO",
                )

            generate_btn = gr.Button(
                "INITIALIZE GENERATION", variant="primary", size="lg"
            )

            with gr.Row():
                active_model = gr.Textbox(
                    label="ACTIVE NEURAL NETWORK",
                    value="gemini-3-pro-image-1x1",
                    interactive=False,
                )

            status_output = gr.Textbox(label="SYSTEM LOG", interactive=False, lines=4)

        with gr.Column(scale=6, elem_id="preview-box"):
            result_image = gr.Image(
                label="RENDER OUTPUT", type="pil", interactive=False
            )

    # Event Wiring
    quality_input.change(
        fn=update_model_preview,
        inputs=[quality_input, ratio_input],
        outputs=active_model,
    )
    ratio_input.change(
        fn=update_model_preview,
        inputs=[quality_input, ratio_input],
        outputs=active_model,
    )

    generate_btn.click(
        fn=generate_image,
        inputs=[prompt_input, quality_input, ratio_input],
        outputs=[result_image, status_output, active_model],
    )

    with gr.Row():
        gr.HTML(
            '<div style="text-align: center; margin-top: 30px; font-family: \'Space Mono\', monospace; font-size: 0.8rem; color: #7B61FF;">CREATED BY <a href="https://it.filatiev.pro" target="_blank" style="color: #00FFFF; text-decoration: none; border-bottom: 1px dashed #00FFFF;">ANDREY FILATIEV</a> // DATA STREAM ACTIVE</div>'
        )

if __name__ == "__main__":
    print(f"🍌 Nano Banana PRO starting on http://127.0.0.1:7860")
    demo.launch()
