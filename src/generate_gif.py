#!/usr/bin/env python3.10
"""Generate animated GIFs demonstrating the Customer Intelligence Platform dashboard."""

import asyncio
import os
import sys

from PIL import Image
from playwright.async_api import async_playwright

import config


async def capture_frame(html_file, output_file, should_crop=True):
    """Capture a screenshot frame (cropped or full page)"""

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Set viewport size
        await page.set_viewport_size({
            "width": config.VIEWPORT_WIDTH_CROPPED, 
            "height": config.VIEWPORT_HEIGHT_CROPPED
        })

        # Navigate to the HTML file
        await page.goto(f"file://{html_file}")
        await page.wait_for_timeout(config.PAGE_LOAD_TIMEOUT)

        if should_crop:
            # Smart cropping logic
            body = await page.query_selector(config.BODY_SELECTOR)

            if body:
                platform_container = await page.query_selector(config.PLATFORM_CONTAINER_SELECTOR)

                if platform_container:
                    container_bbox = await platform_container.bounding_box()

                    # Conservative padding to avoid cutting off content
                    padding = config.CROP_PADDING_PRIMARY

                    crop_x = max(0, container_bbox["x"] - padding)
                    crop_y = max(0, container_bbox["y"] - padding)
                    crop_width = min(
                        container_bbox["width"] + (2 * padding), 
                        config.VIEWPORT_WIDTH_CROPPED
                    )
                    crop_height = container_bbox["height"] + (2 * padding)

                    await page.screenshot(
                        path=output_file,
                        type="png",
                        clip={
                            "x": crop_x,
                            "y": crop_y,
                            "width": crop_width,
                            "height": crop_height,
                        },
                    )
                else:
                    # Fallback: full page
                    await page.screenshot(path=output_file, full_page=True, type="png")
            else:
                # Ultimate fallback: full page
                await page.screenshot(path=output_file, full_page=True, type="png")
        else:
            # Full page screenshot
            await page.screenshot(path=output_file, full_page=True, type="png")

        await browser.close()


def create_enhanced_frames():
    """Create HTML files with different popup and scroll states"""

    # Ensure temp directory exists
    os.makedirs(config.TEMP_DIR, exist_ok=True)

    with open(config.INPUT_HTML_FILE, encoding=config.DEFAULT_ENCODING) as f:
        html_content = f.read()

    # Additional messages for scroll demo
    additional_messages = """
                <div class="message agent">
                    <div class="message-avatar"></div>
                    <div class="message-content">
                        <div class="message-header">
                            <span class="sender-name">Shreya Dutta</span>
                            <span class="message-time">14:38</span>
                        </div>
                        <div class="message-bubble">
                            I've just received confirmation from our billing team. The duplicate charge has been reversed and you should see the credit reflected in your account within the next hour.
                        </div>
                    </div>
                </div>

                <div class="message customer">
                    <div class="message-avatar"></div>
                    <div class="message-content">
                        <div class="message-header">
                            <span class="sender-name">Nikhil Vasa</span>
                            <span class="message-time">14:42</span>
                        </div>
                        <div class="message-bubble">
                            Excellent! I can see the credit has been applied. Thank you for the quick resolution and for setting up the prevention measures.
                        </div>
                        <div class="emotion-indicator">Satisfied</div>
                    </div>
                </div>
"""

    # Insert additional messages
    enhanced_html = html_content.replace(
        '</div>\n\n            <div class="typing-indicator">',
        additional_messages
        + '\n            </div>\n\n            <div class="typing-indicator">',
    )

    # CSS for scroll states
    scroll_css_top = (
        "<style>.conversation-messages { scroll-behavior: smooth; }</style>"
    )
    scroll_css_bottom = """<style>
        .conversation-messages { scroll-behavior: smooth; }
        .conversation-messages .message:nth-child(1),
        .conversation-messages .message:nth-child(2) { display: none; }
    </style>"""

    # Frame states
    frames = [
        (
            f"{config.TEMP_FRAME_PREFIX}1.html",
            enhanced_html.replace(
                '<div class="ai-assistant">',
                '<div class="ai-assistant" style="display: none;">',
            ).replace("</head>", scroll_css_top + "</head>"),
        ),
        (
            f"{config.TEMP_FRAME_PREFIX}2.html",
            enhanced_html.replace(
                '<div class="ai-assistant">',
                '<div class="ai-assistant" style="display: block; transform: scale(1.02); '
                'box-shadow: 0 12px 40px rgba(102, 126, 234, 0.4);">',
            ).replace("</head>", scroll_css_top + "</head>"),
        ),
        (
            f"{config.TEMP_FRAME_PREFIX}3.html",
            enhanced_html.replace(
                '<div class="ai-assistant">',
                '<div class="ai-assistant" style="display: block; transform: scale(1.02); '
                'box-shadow: 0 12px 40px rgba(102, 126, 234, 0.4);">',
            ).replace("</head>", scroll_css_bottom + "</head>"),
        ),
        (
            f"{config.TEMP_FRAME_PREFIX}4.html",
            enhanced_html.replace(
                '<div class="ai-assistant">',
                '<div class="ai-assistant" style="display: none;">',
            ).replace("</head>", scroll_css_bottom + "</head>"),
        ),
    ]

    for filename, content in frames:
        with open(filename, "w", encoding=config.DEFAULT_ENCODING) as f:
            f.write(content)

    return [f[0] for f in frames]


async def create_popup_gif(use_cropping=True):
    """Create GIF with AI popup and scroll demonstration"""

    gif_type = "cropped" if use_cropping else "full"
    print(f"🎬 Creating {gif_type} GIF with AI popup + scroll features...")

    # Create frame HTML files
    frame_files = create_enhanced_frames()

    # Capture screenshots for each frame
    for i, frame_file in enumerate(frame_files, 1):
        await capture_frame(
            os.path.abspath(frame_file),
            f"{config.GIF_FRAME_PREFIX}_{i}.png",
            should_crop=use_cropping,
        )
        # os.remove(frame_file)  # Clean up temp HTML
        print(f"✅ Captured frame {i}/4")

    # Load frame images
    frame_images = []
    for i in range(1, config.GIF_FRAME_COUNT + 1):
        frame_images.append(Image.open(f"{config.GIF_FRAME_PREFIX}_{i}.png"))

    # Animation sequence
    frames = []
    durations = []

    # 1. Clean state
    frames.extend([frame_images[0]] * config.ANIMATION_CLEAN_STATE)
    durations.extend([config.GIF_FRAME_DURATION] * config.ANIMATION_CLEAN_STATE)

    # 2. Popup opens
    frames.extend([frame_images[1]] * config.ANIMATION_POPUP_OPEN)
    durations.extend([config.GIF_FRAME_DURATION] * config.ANIMATION_POPUP_OPEN)

    # 3. Scroll down with popup
    frames.extend([frame_images[2]] * config.ANIMATION_SCROLL_DOWN)
    durations.extend([config.GIF_FRAME_DURATION] * config.ANIMATION_SCROLL_DOWN)

    # 4. Close popup while scrolled
    frames.extend([frame_images[3]] * config.ANIMATION_POPUP_CLOSE)
    durations.extend([config.GIF_FRAME_DURATION] * config.ANIMATION_POPUP_CLOSE)

    # 5. Return to start
    frames.extend([frame_images[0]] * config.ANIMATION_RETURN_START)
    durations.extend([config.GIF_FRAME_DURATION] * config.ANIMATION_RETURN_START)

    # Save GIF
    output_file = config.OUTPUT_GIF_FILE
    frames[0].save(
        output_file,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=config.GIF_OPTIMIZATION,
        quality=config.GIF_QUALITY,
    )

    print(f"✅ GIF created: {output_file}")
    print("🎯 Features: AI popup animation + chat scroll demonstration")
    print(f"📁 Intermediate files preserved in: {config.TEMP_DIR}")


def main():
    """Main function to handle command line arguments and create GIF."""

    # Default to cropped
    use_cropped = True

    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--full":
            use_cropped = False
        elif sys.argv[1] == "--help":
            print("Usage: python3.10 src/generate_gif.py [--full] [--help]")
            print("  --full    Create full page GIF (default is cropped)")
            print("  --help    Show this help message")
            return

    asyncio.run(create_popup_gif(use_cropping=use_cropped))


if __name__ == "__main__":
    main()
