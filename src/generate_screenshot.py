#!/usr/bin/env python3.10
"""Generate screenshots of the Customer Intelligence Platform dashboard."""

import asyncio
import os
import sys

from playwright.async_api import async_playwright

import config


async def capture_screenshot(cropped=True, output_suffix=""):
    """
    Capture a screenshot of the Customer Intelligence Platform

    Args:
        cropped (bool): If True, crops to dashboard content. If False, captures full page.
        output_suffix (str): Optional suffix for output filename
    """
    html_file = config.INPUT_HTML_FILE

    # Determine output filename
    if output_suffix:
        base_name = os.path.splitext(config.OUTPUT_PNG_FILE)[0]
        extension = os.path.splitext(config.OUTPUT_PNG_FILE)[1]
        output_file = f"{base_name}_{output_suffix}{extension}"
    else:
        output_file = config.OUTPUT_PNG_FILE

    # Ensure the HTML file exists
    if not os.path.exists(html_file):
        print(f"❌ HTML file not found: {html_file}")
        return

    # Convert to absolute path for file:// protocol
    html_file = os.path.abspath(html_file)

    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch()
        page = await browser.new_page()

        if cropped:
            # Set larger viewport for cropped mode
            await page.set_viewport_size({
                "width": config.VIEWPORT_WIDTH_CROPPED, 
                "height": config.VIEWPORT_HEIGHT_CROPPED
            })

            # Navigate to the HTML file
            await page.goto(f"file://{html_file}")
            await page.wait_for_timeout(config.PAGE_LOAD_TIMEOUT)

            # Smart cropping logic
            body = await page.query_selector("body")

            if body:
                # Find the platform container for precise cropping
                platform_container = await page.query_selector(config.PLATFORM_CONTAINER_SELECTOR)

                if platform_container:
                    container_bbox = await platform_container.bounding_box()

                    # Conservative padding to avoid cutting off content
                    padding = config.CROP_PADDING_PRIMARY

                    crop_x = max(0, container_bbox["x"] - padding)
                    crop_y = max(0, container_bbox["y"] - padding)
                    crop_width = min(container_bbox["width"] + (2 * padding), config.VIEWPORT_WIDTH_CROPPED)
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

                    print(f"✅ Smart cropped screenshot saved: {output_file}")
                    print(f"📐 Dimensions: {int(crop_width)}x{int(crop_height)}")
                    print("🎯 All dashboard content preserved")
                else:
                    # Fallback: body crop
                    body_bbox = await body.bounding_box()
                    padding = config.CROP_PADDING_FALLBACK
                    await page.screenshot(
                        path=output_file,
                        type="png",
                        clip={
                            "x": max(0, body_bbox["x"]),
                            "y": max(0, body_bbox["y"]),
                            "width": min(body_bbox["width"] + padding, config.VIEWPORT_WIDTH_CROPPED),
                            "height": body_bbox["height"] + padding,
                        },
                    )
                    print(f"✅ Body-cropped screenshot saved: {output_file}")
            else:
                # Ultimate fallback - full page
                await page.screenshot(path=output_file, full_page=True, type="png")
                print(f"⚠️  Using full page screenshot: {output_file}")
        else:
            # Full page mode
            await page.set_viewport_size({
                "width": config.VIEWPORT_WIDTH_FULL, 
                "height": config.VIEWPORT_HEIGHT_FULL
            })

            # Navigate to the HTML file
            await page.goto(f"file://{html_file}")
            await page.wait_for_timeout(config.PAGE_LOAD_TIMEOUT_FULL)

            # Take full page screenshot
            await page.screenshot(path=output_file, full_page=True, type="png")

            print(f"✅ Full page screenshot saved: {output_file}")

        await browser.close()


def show_help():
    """Display help information"""
    print("🖼️  Customer Intelligence Platform Screenshot Generator")
    print("")
    print("Usage: python3.10 src/generate_screenshot.py [options]")
    print("")
    print("Options:")
    print("  --cropped    Generate cropped screenshot (default)")
    print("  --full       Generate full page screenshot")
    print("  --both       Generate both cropped and full versions")
    print("  --help       Show this help message")
    print("")
    print("Examples:")
    print("  python3.10 src/generate_screenshot.py")
    print("  python3.10 src/generate_screenshot.py --cropped")
    print("  python3.10 src/generate_screenshot.py --full")
    print("  python3.10 src/generate_screenshot.py --both")


async def main():
    """Main function to handle command line arguments"""

    # Default behavior
    generate_cropped = True
    generate_full = False

    # Parse command line arguments
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()

        if arg == "--help" or arg == "-h":
            show_help()
            return
        elif arg == "--full":
            generate_cropped = False
            generate_full = True
        elif arg == "--cropped":
            generate_cropped = True
            generate_full = False
        elif arg == "--both":
            generate_cropped = True
            generate_full = True
        else:
            print(f"❌ Unknown option: {arg}")
            print("Use --help for usage information")
            return

    # Generate screenshots
    if generate_cropped:
        await capture_screenshot(cropped=True)

    if generate_full:
        await capture_screenshot(cropped=False, output_suffix="full")

    if generate_cropped and generate_full:
        print("")
        print("🎉 Both cropped and full screenshots generated!")


if __name__ == "__main__":
    asyncio.run(main())
