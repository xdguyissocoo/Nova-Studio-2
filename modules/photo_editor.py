"""Photo Editor Module for Nova Studio 2.

Image editing and enhancement tools - manual only, no AI, no camera.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageFilter, ImageEnhance, ImageOps


class PhotoEditorModule:
    """Photo editing module - manual adjustments only, no AI features."""

    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.name = "photo"
        self.original_image = None
        self.current_image = None
        self.history = []
        self.frame = tk.Frame(parent, bg="#f0f3f8")
        self.setup_ui()

    def setup_ui(self):
        """Set up the photo editor UI."""
        # Toolbar
        toolbar = tk.Frame(self.frame, bg=self.app.colors["bg_secondary"], height=50)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        toolbar.pack_propagate(False)

        # Import button
        tk.Button(
            toolbar, text="Import Image",
            font=("Segoe UI", 9),
            bg=self.app.colors["bg_accent"], foreground="white",
            cursor="hand2",
            command=self.import_image
        ).pack(side=tk.LEFT, padx=5)

        # Undo/Redo
        tk.Button(toolbar, text="Undo\tCtrl+Z",
                  font=("Segoe UI", 9), cursor="hand2",
                  command=self.undo_action).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text="Redo\tCtrl+Y",
                  font=("Segoe UI", 9), cursor="hand2",
                  command=self.redo_action).pack(side=tk.LEFT, padx=5)

        # Canvas area
        self.canvas_area = tk.Frame(
            self.frame, relief=tk.SUNKEN, borderwidth=1,
            bg=self.app.colors["border"]
        )
        self.canvas_area.pack(fill=tk.BOTH, expand=True, pady=10)

        self.canvas_label = tk.Label(
            self.canvas_area,
            text="No image loaded\nClick 'Import Image' to begin",
            bg=self.app.colors["border"], fg=self.app.colors["fg_light"],
            font=("Segoe UI", 11), justify=tk.CENTER
        )
        self.canvas_label.pack(expand=True)

        # Controls
        controls = tk.LabelFrame(
            self.frame, text="Manual Adjustments",
            font=("Segoe UI", 10, "bold"),
            bg=self.app.colors["bg_primary"], fg=self.app.colors["fg_primary"]
        )
        controls.pack(fill=tk.X, padx=10, pady=5)

        # Brightness
        tk.Label(controls, text="Brightness:",
                 bg=self.app.colors["bg_primary"], fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.brightness_scale = tk.Scale(
            controls, from_=-100, to=100, orient=tk.HORIZONTAL,
            length=200, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"], highlightthickness=0,
            troughcolor=self.app.colors["bg_primary"],
            command=self.apply_brightness
        )
        self.brightness_scale.set(0)
        self.brightness_scale.pack(fill=tk.X, pady=2)

        # Contrast
        tk.Label(controls, text="Contrast:",
                 bg=self.app.colors["bg_primary"], fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.contrast_scale = tk.Scale(
            controls, from_=0, to=200, orient=tk.HORIZONTAL,
            length=200, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"],
            highlightthickness=0, troughcolor=self.app.colors["bg_primary"],
            command=self.apply_contrast
        )
        self.contrast_scale.set(100)
        self.contrast_scale.pack(fill=tk.X, pady=2)

        # Saturation
        tk.Label(controls, text="Saturation:",
                 bg=self.app.colors["bg_primary"], fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.saturation_scale = tk.Scale(
            controls, from_=0, to=200, orient=tk.HORIZONTAL,
            length=200, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"],
            highlightthickness=0, troughcolor=self.app.colors["bg_primary"],
            command=self.apply_saturation
        )
        self.saturation_scale.set(100)
        self.saturation_scale.pack(fill=tk.X, pady=2)

        # Export
        btn_bar = tk.Frame(self.frame, bg=self.app.colors["bg_primary"])
        btn_bar.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(btn_bar, text="Export Image...",
                  font=("Segoe UI", 9, "bold"),
                  bg=self.app.colors["bg_accent"], foreground="white",
                  cursor="hand2",
                  command=self.export_image).pack(side=tk.RIGHT)

    def import_image(self):
        """Import an image file."""
        filepath = filedialog.askopenfilename(
            title="Import Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.webp *.bmp *.tiff"),
                ("PNG files", "*.png"), ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        if not filepath:
            return
        try:
            self.save_history_state()
            self.original_image = Image.open(filepath)
            self.current_image = self.original_image.copy()
            self.display_image(self.current_image)
            filename = os.path.basename(filepath)
            self.app.status_bar.config(
                text=f"Loaded: {filename} ({self.current_image.size[0]}x{self.current_image.size[1]})"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import image:\n{str(e)}")

    def display_image(self, image):
        """Display an image on the canvas."""
        canvas_width = self.canvas_area.winfo_width()
        canvas_height = self.canvas_area.winfo_height()
        if canvas_width < 200:
            canvas_width = 800
        if canvas_height < 200:
            canvas_height = 600
        img_ratio = image.width / image.height
        canvas_ratio = canvas_width / canvas_height
        if canvas_ratio >= img_ratio:
            new_width = canvas_width
            new_height = int(new_width / img_ratio)
        else:
            new_height = canvas_height
            new_width = int(new_height * img_ratio)
        resized = image.resize((new_width, new_height), Image.LANCZOS)
        self.photo = tk.PhotoImage(resized)
        self.canvas_label.config(image=self.photo, text="")
        self.canvas_label.image = self.photo

    def save_history_state(self):
        if self.current_image:
            state = self.current_image.copy()
            self.history.append(state)
            if len(self.history) > 20:
                self.history = self.history[-20:]

    def undo_action(self):
        if not self.history:
            return
        self.history = self.history[:-1]
        if self.history:
            previous = self.history.pop()
            self.current_image = previous
            self.display_image(previous)

    def redo_action(self):
        pass  # Not fully implemented

    def auto_enhance(self):
        if not self.current_image:
            messagebox.showinfo("Enhance", "Please import an image first.")
            return
        try:
            self.save_history_state()
            enhanced = self.current_image.copy()
            # Manual auto-contrast (no AI)
            enhanced = enhanced.point(
                lambda x: min(255, max(0, 2 * x - 128))
            )
            enhancer = ImageEnhance.Color(enhanced)
            enhanced = enhancer.enhance(1.1)
            self.current_image = enhanced
            self.display_image(enhanced)
            self.app.status_bar.config(text="Manual enhance applied")
            messagebox.showinfo("Enhance", "Manual enhancement applied!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to enhance:\n{str(e)}")

    def show_filters(self):
        if not self.current_image:
            messagebox.showinfo("Filters", "Please import an image first.")
            return
        filter_dlg = tk.Toplevel(self.frame)
        filter_dlg.title("Filters")
        filter_dlg.geometry("300x400")
        filter_dlg.configure(bg=self.app.colors["bg_primary"])
        filter_dlg.transient(self.frame)
        filter_dlg.grab_set()
        tk.Label(filter_dlg, text="Available Filters",
                 font=("Segoe UI", 12, "bold"),
                 bg=self.app.colors["bg_primary"], fg=self.app.colors["fg_primary"]
                 ).pack(pady=15)
        filters = [
            ("Grayscale", self.apply_grayscale),
            ("Sepia", self.apply_sepia),
            ("Blur", self.apply_blur),
            ("Sharpen", self.sharpen_image),
        ]
        for i, (name, command) in enumerate(filters):
            btn = tk.Button(filter_dlg, text=name,
                           font=("Segoe UI", 10),
                           bg=self.app.colors["bg_secondary"],
                           fg=self.app.colors["fg_primary"],
                           cursor="hand2",
                           width=20,
                           command=lambda c=command, d=filter_dlg: [c(), d.destroy()]
                           )
            btn.pack(pady=5, fill=tk.X, padx=20)
        tk.Button(filter_dlg, text="Cancel",
                  font=("Segoe UI", 9),
                  bg=self.app.colors["border"], fg=self.app.colors["fg_primary"],
                  cursor="hand2",
                  command=filter_dlg.destroy).pack(pady=15)

    def apply_grayscale(self):
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.convert("L")
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Grayscale applied")

    def apply_sepia(self):
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.convert("RGB")
        sepia = self.current_image.copy()
        width, height = sepia.size
        for y in range(height):
            for x in range(width):
                r, g, b = sepia.load()[x, y]
                new_r = int(0.393 * r + 0.769 * g + 0.189 * b)
                new_g = int(0.349 * r + 0.686 * g + 0.168 * b)
                new_b = int(0.272 * r + 0.534 * g + 0.131 * b)
                sepia.load()[x, y] = (min(255, new_r), min(255, new_g), min(255, new_b))
        self.current_image = sepia
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Sepia applied")

    def apply_blur(self):
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.filter(ImageFilter.BLUR)
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Blur applied")

    def sharpen_image(self):
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.filter(ImageFilter.SHARPEN)
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Sharpen applied")

    def apply_brightness(self, value):
        if not self.current_image:
            return
        try:
            enhancer = ImageEnhance.Brightness(self.current_image)
            factor = float(value) / 100 + 1.0
            self.current_image = enhancer.enhance(factor)
            self.display_image(self.current_image)
        except:
            pass

    def apply_contrast(self, value):
        if not self.current_image:
            return
        try:
            enhancer = ImageEnhance.Contrast(self.current_image)
            factor = float(value) / 100
            self.current_image = enhancer.enhance(factor)
            self.display_image(self.current_image)
        except:
            pass

    def apply_saturation(self, value):
        if not self.current_image:
            return
        try:
            enhancer = ImageEnhance.Color(self.current_image)
            factor = float(value) / 100
            self.current_image = enhancer.enhance(max(factor, 0.1))
            self.display_image(self.current_image)
        except:
            pass

    def export_image(self):
        if not self.current_image:
            messagebox.showinfo("Export", "No image to export. Import an image first.")
            return
        filepath = filedialog.asksaveasfilename(
            title="Export Image",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg"),
                ("WebP files", "*.webp"),
                ("All files", "*.*")
            ]
        )
        if not filepath:
            return
        try:
            ext = os.path.splitext(filepath)[1].lower()
            if ext in ('.jpg', '.jpeg'):
                self.current_image.convert("RGB").save(filepath, "JPEG", quality=95)
            elif ext == '.webp':
                self.current_image.save(filepath, "WEBP", quality=95)
            else:
                self.current_image.save(filepath)
            self.app.status_bar.config(text=f"Exported: {os.path.basename(filepath)}")
            messagebox.showinfo("Export Successful",
                                f"Image exported to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Export Error",
                                f"Failed to export:\n{str(e)}")