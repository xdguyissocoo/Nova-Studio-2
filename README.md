# Nova Studio 2

Creative Productivity Suite - Manual Tools Only.

## Overview

Nova Studio 2 is a clean, modular desktop application for creative work.
**NO AI tools, NO camera features, NO image models.**

Purely manual creative tools for:
- Image editing with manual adjustments
- Vector graphics drawing
- Video timeline editing
- Audio waveform editing
- Design layout creation

This is a tkinter-based desktop app that requires X11/Wayland
to run on Linux. For headless environments, see the console
alternative.

## Features (100% Manual, No AI)

### Image Editor
- Import and manually edit raster images
- Apply filters: grayscale, sepia, blur, sharpen
- Adjust brightness, contrast, and saturation manually
- Auto-enhance using manual algorithms (no AI)
- Export in multiple formats (PNG, JPEG, WebP)

### Vector Graphics
- Draw shapes: rectangle, circle, line, arrow, text
- Adjust stroke width and colors manually
- Create scalable graphics
- Export as SVG format

### Video Tools
- Import video clips (MP4, AVI, MKV, MOV)
- Manual timeline-based editing interface
- Add transitions between clips manually
- Trim and combine videos manually
- Render and export videos

### Audio Editor
- Import audio tracks (WAV, MP3, FLAC, OGG)
- Visualize audio as waveforms (manual visualization)
- Apply effects manually: fade in/out, normalize
- Adjust volume levels manually
- Export in multiple audio formats

### Design Tools
- Multiple template presets: Poster, Social Media,
  Presentation, Flyer, Business Card
- Create with custom dimensions
- Add text, shapes, and images manually
- Export as PNG or PDF
- No AI generation - purely manual design

## Platform Support

- ✅ Linux (requires X11 or Wayland display)
- ✅ Windows (via Python)
- ✅ macOS (via Python)

**Note**: This is a desktop GUI application. For headless/
Termux environments, a curses/console version is available.

## Installation

### Linux (with Desktop/X11)

```bash
# Clone the repository
git clone https://github.com/xdguyissocoo/nova-studio-2

# Navigate to project directory
cd nova-studio-2

# Run the application
python3 main.py
```

### If you get "no display name" error

You need an X11 or Wayland display server running.
On Debian/Ubuntu/Kali with XFCE:
```bash
sudo apt install xorg
startx  # or your display manager
python3 main.py
```

### Windows

```cmd
git clone https://github.com/xdguyissocoo/nova-studio-2
cd nova-studio-2
python main.py
```

### macOS

```bash
git clone https://github.com/xdguyissocoo/nova-studio-2
cd nova-studio-2
python3 main.py
```

## Development

```bash
# Install dependencies
pip install Pillow

# Run the application
python3 main.py
```

## Project Structure

```
nova-studio-2/
├── main.py              # Main application entry point
├── README.md            # This file
├── requirements.txt     # Dependencies
└── modules/             # Individual tool modules
    ├── photo_editor.py      # Image editing (manual)
    ├── vector_graphics.py   # Vector drawing (manual)
    ├── video_editor.py      # Video editing (manual)
    ├── audio_editor.py      # Audio editing (manual)
    └── design_tools.py      # Design tools (manual)
```

## Philosophy

- **100% Manual tools**: No AI, no auto-generation, no camera
- **Modular design**: Each tool is a separate extensible module
- **Cross-platform**: Write once, run anywhere with Python
- **Simple and intuitive**: Clean UI without overwhelming features
- **Open source**: Free to use, modify, and distribute
- **Respect your privacy**: No data sent to external services

## License

MIT License - see the repository for full text.

## Source Code

https://github.com/xdguyissocoo/nova-studio-2