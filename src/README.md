# Customer Intelligence Platform Toolkit

This directory contains the core toolkit for generating screenshots and animated GIFs of the Customer Intelligence Platform dashboard.

## Toolkit Components

### Core Scripts

- **`generate_screenshot.py`** - Screenshot generation with smart cropping
- **`generate_gif.py`** - Animated GIF creation with multi-frame sequences  
- **`config.py`** - Centralized configuration management

### Configuration

All settings are centralized in `config.py` for easy customization:

#### Browser Settings

- Viewport dimensions for cropped and full-page modes
- Page load timeout values

#### Cropping Settings

- Padding values for content preservation
- CSS selectors for element targeting

#### Animation Settings

- Frame counts and durations
- Quality and optimization parameters
- Timing for each animation sequence

#### File Paths

- Input HTML file location (`../input/`)
- Output file destinations (`../output/`)
- Temporary file naming conventions

## Architecture

### Screenshot Generation

1. **HTML Loading**: Reads dashboard HTML from input directory
2. **Browser Automation**: Uses Playwright for rendering
3. **Smart Cropping**: Detects platform container boundaries
4. **Output Management**: Saves to output directory with proper naming

### GIF Creation

1. **Frame Generation**: Creates multiple HTML variants for animation states
2. **State Management**: Handles popup visibility and scroll positions
3. **Image Capture**: Screenshots each frame with consistent cropping
4. **Animation Assembly**: Combines frames with configurable timing
5. **Optimization**: Applies compression and quality settings

### Key Features

#### Adaptive Cropping

- Primary padding for content preservation
- Fallback mechanisms for different layouts
- Viewport-aware boundary detection

#### Animation Sequences

- Clean state → Popup open → Scroll demonstration → Return
- Configurable timing for each transition
- Frame optimization for smooth playback

#### Error Handling

- File existence validation
- Browser automation error recovery
- Graceful fallback modes

## Dependencies

- **Playwright**: Browser automation and screenshot capture
- **Pillow (PIL)**: Image processing and GIF assembly
- **asyncio**: Asynchronous operations for performance

## Usage Patterns

The toolkit features **smart path detection** and can be run from either location:

```bash
# From project root
python3.10 src/generate_screenshot.py [options]
python3.10 src/generate_gif.py [options]

# OR from src directory
cd src
python3.10 generate_screenshot.py [options]
python3.10 generate_gif.py [options]
```

The toolkit automatically detects the execution directory and adjusts file paths accordingly, ensuring maximum developer flexibility.

## Extensibility

### Adding New Animation States

1. Extend `create_enhanced_frames()` in `generate_gif.py`
2. Add new frame configurations to the frames list
3. Update `GIF_FRAME_COUNT` in config if needed

### Customizing Output

1. Modify file path patterns in `config.py`
2. Adjust viewport dimensions for different screen sizes
3. Fine-tune animation timing and quality settings

### Browser Configuration

1. Update Playwright launch options for headless/headed mode
2. Modify viewport settings for responsive testing
3. Adjust timeout values for slower systems

## Development Notes

- All hardcoded values have been extracted to `config.py`
- File paths use relative addressing for portability
- Error handling includes graceful degradation
- PEP 8 compliant with comprehensive type hints
- Modular design enables easy maintenance and extension
