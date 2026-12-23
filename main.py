#!/usr/bin/env python3
"""Nova Studio 2 - Creative Productivity Suite.

A clean, modular desktop application for creative work.
NO AI tools, NO camera features, NO image models.
Purely manual creative tools for image editing, vector graphics,
video processing, audio editing, and design.

This is a tkinter-based desktop app that requires X11/Wayland
to run on Linux. For headless/Termux environments, see the
curses/console alternative.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sys
import json
from datetime import datetime


# Application configuration
APP_NAME = "Nova Studio 2"
APP_VERSION = "2.0.0"
WINDOW_GEOMETRY = "1400x900"


class NovaStudio2App:
    """Main application class for Nova Studio 2."""

    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry(WINDOW_GEOMETRY)
        self.root.minsize(1200, 700)
        self.root.configure(bg="#f0f3f8")

        # Track projects
        self.projects = []
        self.current_project = None

        # Color scheme - clean and professional
        self.colors = {
            "bg_primary": "#f0f3f8",
            "bg_secondary": "#e4e7eb",
            "bg_accent": "#2c3e50",
            "fg_primary": "#2c3e50",
            "fg_secondary": "#6c777e",
            "fg_light": "#a4b0b8",
            "border": "#d5d8dc",
            "success": "#27ae60",
            "warning": "#e67e22",
        }

        # Setup UI
        self.setup_styles()
        self.setup_menu()
        self.setup_main_layout()

        # Initialize modules
        self.modules = self.initialize_modules()
        self.active_module = None

        # Show welcome
        self.show_welcome()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=self.colors["bg_primary"])
        style.configure("TButton", padding=6, font=("Segoe UI", 10))
        style.configure("TLabel", background=self.colors["bg_primary"], font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"),
                        background=self.colors["bg_primary"], foreground=self.colors["fg_primary"])
        style.configure("Module.TButton", font=("Segoe UI", 12, "bold"), padding=14)
        style.configure("Status.TLabel", background=self.colors["bg_primary"],
                        foreground=self.colors["fg_light"], font=("Segoe UI", 9))

    def setup_menu(self):
        menubar = tk.Menu(self.root, tearoff=0, font=("Segoe UI", 9),
                          bg=self.colors["bg_secondary"], fg=self.colors["fg_primary"])

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        file_menu.add_command(label="New Project\tCtrl+N", command=self.new_project)
        file_menu.add_command(label="Open Project...\tCtrl+O", command=self.open_project)
        file_menu.add_separator()
        file_menu.add_command(label="Import Resources", command=self.import_resources)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", accelerator="Alt+F4", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        help_menu.add_command(label="Documentation", command=self.show_docs)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    def setup_main_layout(self):
        self.main_container = ttk.Frame(self.root, style="TFrame")
        self.main_container.pack(fill=tk.BOTH, expand=True)

        # Sidebar
        self.sidebar = ttk.Frame(self.main_container, width=240, style="TFrame")
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=0, pady=0)
        self.sidebar.pack_propagate(False)

        # Content area
        self.content_area = ttk.Frame(self.main_container, style="TFrame")
        self.content_area.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True,
                              padx=20, pady=20)

        # Header
        self.header = ttk.Frame(self.content_area, style="TFrame", height=60)
        self.header.pack(fill=tk.X, pady=(0, 15))
        self.header.pack_propagate(False)

        # Status bar
        self.status_bar = ttk.Label(self.content_area, text="Ready", style="Status.TLabel")
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=5)

    def initialize_modules(self):
        """Initialize all available modules (NO AI tools)."""
        import importlib

        modules = {}
        module_files = [
            "modules.photo_editor",
            "modules.vector_graphics",
            "modules.video_editor",
            "modules.audio_editor",
            "modules.design_tools",
        ]

        for mod_path in module_files:
            try:
                # Handle both dotted path and importlib
                mod = importlib.import_module(mod_path)
                # Get the class
                class_name = mod_path.split(".")[-1].replace("_", "") + "Module"
                if hasattr(mod, class_name):
                    cls = getattr(mod, class_name)
                    instance = cls(self.content_area, self)
                    key = mod_path.split(".")[-1]
                    modules[key] = instance
            except ImportError:
                pass

        return modules

    def show_welcome(self):
        """Show the welcome screen."""
        for widget in self.content_area.winfo_children():
            widget.destroy()

        # Header
        ttk.Label(self.header, text="🎨 Nova Studio 2",
                  style="Header.TLabel").pack(side=tk.LEFT)
        ttk.Label(self.header, text=f"v{APP_VERSION}",
                  foreground=self.colors["fg_light"]).pack(side=tk.RIGHT)

        # Welcome frame
        welcome = ttk.Frame(self.content_area, padding=80)
        welcome.pack(expand=True)

        ttk.Label(welcome, text="Welcome to Nova Studio 2",
                  style="Header.TLabel").pack(pady=(0, 10))
        ttk.Label(welcome, text="Creative productivity suite with modular tools",
                  foreground=self.colors["fg_light"], font=("Segoe UI", 12)).pack(pady=(0, 40))

        # Module cards
        cards = ttk.Frame(welcome)
        cards.pack()

        modules_welcome = [
            ("🖼️", "Image Editor", "Import, enhance, and edit images",
             "Filters, adjustments, import/export, no AI"),
            ("✏️", "Vector Graphics", "Create resolution-independent illustrations",
             "Shapes, paths, SVG export, no AI"),
            ("🎥", "Video Tools", "Edit and process video content",
             "Timeline, clips, transitions, no AI"),
            ("🎵", "Audio Editor", "Work with audio tracks and sound",
             "Waveform, effects, export, no AI"),
            ("🖌️", "Design Tools", "Create layouts and graphics",
             "Templates, posters, social media, no AI"),
        ]

        for i, (icon, title, desc, detail) in enumerate(modules_welcome):
            row, col = divmod(i, 3)
            card = tk.Frame(cards, relief=tk.RAISED, borderwidth=1,
                           bg=self.colors["bg_secondary"], cursor="hand2")
            card.grid(row=row, column=col, padx=10, pady=10, sticky="ew")
            cards.columnconfigure(i, weight=1)

            card_content = tk.Frame(card, padding=20)
            card_content.pack(fill=tk.BOTH, expand=True)

            tk.Label(card_content, text=icon, font=("Segoe UI", 32),
                   foreground=self.colors["bg_accent"]).pack(pady=(0, 10))
            tk.Label(card_content, text=title, font=("Segoe UI", 14, "bold"),
                   foreground=self.colors["fg_primary"]).pack()
            tk.Label(card_content, text=desc, foreground=self.colors["fg_secondary"],
                   font=("Segoe UI", 9), justify=tk.CENTER).pack(pady=(5, 0))
            tk.Label(card_content, text=detail, foreground=self.colors["fg_light"],
                   font=("Segoe UI", 8), justify=tk.CENTER).pack()

            btn = tk.Button(card_content, text="Get Started",
                           font=("Segoe UI", 9, "bold"),
                           bg=self.colors["bg_accent"], foreground="white",
                           padx=20, pady=5, cursor="hand2",
                           command=lambda t=title: self.open_module(t))
            btn.pack(pady=10)

        ttk.Label(welcome, text=f"{APP_NAME} v{APP_VERSION} | Modular design",
                  foreground=self.colors["fg_light"], font=("Segoe UI", 8)
                  ).pack(side=tk.BOTTOM, pady=20)

    def open_module(self, module_name):
        """Open a specific module."""
        for widget in self.content_area.winfo_children():
            widget.destroy()

        ttk.Button(self.content_area, text="← Back to Nova Studio 2",
                   command=self.show_welcome).pack(anchor=tk.W, pady=(0, 15))
        ttk.Label(self.content_area, text=f"{module_name} Tools",
                  style="Header.TLabel").pack(anchor=tk.W, pady=(0, 15))

        if module_name in self.modules:
            module = self.modules[module_name]
            module.show()
            self.active_module = module
        else:
            ttk.Label(self.content_area,
                      text=f"Module '{module_name}' under development",
                      foreground=self.colors["fg_light"]).pack(expand=True)

    # Project management

    def new_project(self):
        self.status_bar.config(text="Creating new project...")
        if self.active_module and hasattr(self.active_module, 'new_project'):
            self.active_module.new_project()
        else:
            messagebox.showinfo("New Project",
                                "Create a project from a module below")
        self.status_bar.config(text="Ready")

    def open_project(self):
        filepath = filedialog.askopenfilename(
            title="Open Project",
            filetypes=[("Nova Project", "*.n2proj"),
                       ("JSON", "*.json"), ("All files", "*.*")])
        if filepath:
            self.status_bar.config(text=f"Opening: {os.path.basename(filepath)}")
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                self.current_project = filepath
                self.status_bar.config(text="Project loaded")
                messagebox.showinfo("Open Project", f"Opened: {os.path.basename(filepath)}")
            except Exception as e:
                self.status_bar.config(text="Error opening project")
                messagebox.showerror("Error", f"Failed: {str(e)}")

    def import_resources(self):
        filepath = filedialog.askopenfilename(
            title="Import Resources",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.svg *.webp"),
                       ("Video", "*.mp4 *.avi *.mkv *.mov"),
                       ("Audio", "*.wav *.mp3 *.flac *.ogg"),
                       ("All files", "*.*")])
        if filepath:
            self.status_bar.config(text=f"Importing: {os.path.basename(filepath)}")
            messagebox.showinfo("Import Resource",
                                f"Resource imported:\n{os.path.basename(filepath)}")

    # Utils

    def show_docs(self):
        docs = f"""{APP_NAME} v{APP_VERSION}

Documentation:
• Modular architecture with 5 creative tool categories
• File formats: PNG, JPEG, SVG, MP4, MOV, WAV, MP3
• Projects saved in .n2proj format
• Cross-platform: Linux, Windows, macOS
• NO AI tools, NO camera features, NO image models

For source code and contributions:
https://github.com/xdguyissocoo/nova-studio-2"""
        messagebox.showinfo("Documentation", docs)

    def show_about(self):
        about = f"""{APP_NAME} v{APP_VERSION}

A creative productivity suite for modern workflows.

• 5 modular tools: Image, Vector, Video, Audio, Design
• Clean, intuitive interface
• Cross-platform compatibility
• NO AI tools, NO camera features, NO image models
• Open source under MIT License

© 2026 AegisBrowser

Source: https://github.com/xdguyissocoo/nova-studio-2"""
        messagebox.showinfo("About", about)


def main():
    root = tk.Tk()
    app = NovaStudio2App(root)
    root.mainloop()


if __name__ == "__main__":
    main()