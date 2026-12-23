"""Vector Graphics Module for Nova Studio 2.

Manual vector drawing tools - no AI, no auto-shapes generation.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class VectorGraphicsModule:
    """Vector graphics module for manual drawing of shapes."""

    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.name = "vector"
        self.shapes = []
        self.frame = tk.Frame(parent, bg="#f0f3f8")
        self.setup_ui()

    def setup_ui(self):
        """Set up the vector graphics UI."""
        # Toolbar
        toolbar = tk.Frame(self.frame, bg=self.app.colors["bg_secondary"], height=50)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        toolbar.pack_propagate(False)

        # Shape selection
        tk.Label(toolbar, text="Shape:",
                 bg=self.app.colors["bg_secondary"], fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(10, 5))
        self.shape_var = tk.StringVar(value="rectangle")
        for shape in ["Rectangle", "Circle", "Line", "Arrow", "Text"]:
            tk.Radiobutton(toolbar, text=shape,
                          variable=self.shape_var, value=shape,
                          bg=self.app.colors["bg_secondary"],
                          fg=self.app.colors["fg_primary"],
                          font=("Segoe UI", 9), cursor="hand2"
                          ).pack(side=tk.LEFT, padx=2)

        # Color button
        tk.Label(toolbar, text="Color:",
                 bg=self.app.colors["bg_secondary"], fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(20, 5))
        self.color_btn = tk.Button(toolbar, text="□", width=2,
                                   bg="black", fg="white",
                                   cursor="hand2",
                                   command=self.choose_color)
        self.color_btn.pack(side=tk.LEFT, padx=2)

        # Clear button
        tk.Button(toolbar, text="Clear",
                  cursor="hand2", command=self.clear_canvas
                  ).pack(side=tk.RIGHT, padx=5)

        # Canvas
        self.canvas_area = tk.Frame(self.frame, relief=tk.SUNKEN, borderwidth=1,
                                    bg="white")
        self.canvas_area.pack(fill=tk.BOTH, expand=True, pady=10)
        self.canvas = tk.Canvas(self.canvas_area, bg="white",
                                highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Mouse bindings
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

        # Info
        self.info_label = tk.Label(self.frame,
                          text="Select a shape from the toolbar to draw",
                          bg=self.app.colors["bg_primary"],
                          fg=self.app.colors["fg_light"],
                          font=("Segoe UI", 9))
        self.info_label.pack(pady=5)

        # Stroke width
        controls = tk.LabelFrame(self.frame, text="Properties",
                                  font=("Segoe UI", 10, "bold"),
                                  bg=self.app.colors["bg_primary"],
                                  fg=self.app.colors["fg_primary"])
        controls.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(controls, text="Stroke Width:",
                 bg=self.app.colors["bg_primary"], fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.stroke_scale = tk.Scale(controls, from_=1, to=20, orient=tk.HORIZONTAL,
                                      length=150,
                                      bg=self.app.colors["bg_secondary"],
                                      fg=self.app.colors["fg_primary"],
                                      command=self.update_stroke)
        self.stroke_scale.set(2)
        self.stroke_scale.pack(fill=tk.X, pady=2)

        # Export
        btn_bar = tk.Frame(self.frame, bg=self.app.colors["bg_primary"])
        btn_bar.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(btn_bar, text="Export SVG",
                  font=("Segoe UI", 9, "bold"),
                  bg=self.app.colors["bg_accent"], foreground="white",
                  cursor="hand2",
                  command=self.export_svg).pack(side=tk.RIGHT)

    def choose_color(self):
        import tkinter.colorchooser
        color = tkinter.colorchooser.askcolor(
            title="Choose Color",
            initialcolor=self.color_btn.cget("bg")
        )
        if color[1]:
            try:
                self.color_btn.config(bg=color[1])
            except:
                pass

    def clear_canvas(self):
        self.canvas.delete("all")
        self.shapes = []
        self.info_label.config(text="Canvas cleared - select a shape to draw")

    def on_click(self, event):
        self.start_x = event.x
        self.start_y = event.y

    def on_drag(self, event):
        shape_type = self.shape_var.get()
        self.canvas.delete("preview")
        if shape_type == "Rectangle":
            self.canvas.create_rectangle(self.start_x, self.start_y,
                                          event.x, event.y,
                                          outline=self.color_btn.cget("bg"),
                                          width=self.stroke_scale.get(),
                                          tags="preview")
        elif shape_type == "Circle":
            radius = max(1, int(((event.x - self.start_x)**2 +
                                  (event.y - self.start_y)**2)**0.5))
            self.canvas.create_oval(self.start_x - radius, self.start_y - radius,
                                     self.start_x + radius, self.start_y + radius,
                                     outline=self.color_btn.cget("bg"),
                                     width=self.stroke_scale.get(),
                                     tags="preview")
        elif shape_type == "Line":
            self.canvas.create_line(self.start_x, self.start_y, event.x, event.y,
                                     fill=self.color_btn.cget("bg"),
                                     width=self.stroke_scale.get(),
                                     tags="preview")
        elif shape_type == "Arrow":
            self.canvas.create_line(self.start_x, self.start_y, event.x, event.y,
                                     fill=self.color_btn.cget("bg"),
                                     width=self.stroke_scale.get(),
                                     arrow=tk.LAST,
                                     tags="preview")

    def on_release(self, event):
        shape_type = self.shape_var.get()
        color = self.color_btn.cget("bg")
        if shape_type == "Rectangle":
            shape_id = self.canvas.create_rectangle(self.start_x, self.start_y,
                                                   event.x, event.y,
                                                   outline=color,
                                                   width=self.stroke_scale.get())
        elif shape_type == "Circle":
            radius = max(1, int(((event.x - self.start_x)**2 +
                                  (event.y - self.start_y)**2)**0.5))
            shape_id = self.canvas.create_oval(self.start_x - radius, self.start_y - radius,
                                                self.start_x + radius, self.start_y + radius,
                                                outline=color,
                                                width=self.stroke_scale.get())
        elif shape_type == "Line":
            shape_id = self.canvas.create_line(self.start_x, self.start_y, event.x, event.y,
                                                fill=color,
                                                width=self.stroke_scale.get())
        elif shape_type == "Arrow":
            shape_id = self.canvas.create_line(self.start_x, self.start_y, event.x, event.y,
                                                fill=color,
                                                width=self.stroke_scale.get(),
                                                arrow=tk.LAST)
        elif shape_type == "Text":
            text = tk.simpledialog.askstring("Text", "Enter text:",
                                              initialvalue="Your text here")
            if text:
                shape_id = self.canvas.create_text(
                    (self.start_x + event.x) / 2,
                    (self.start_y + event.y) / 2,
                    text=text, fill=color,
                    font=("Segoe UI", int(self.stroke_scale.get()))
                )
        self.shapes.append({"id": shape_id, "type": shape_type,
                           "color": color,
                           "bbox": self.canvas.bbox(shape_id)})
        self.info_label.config(text=f"{shape_type} drawn successfully")

    def update_stroke(self, value):
        try:
            self.canvas.itemconfig("preview", width=float(value))
        except:
            pass

    def export_svg(self):
        xmin = ymin = 1e9
        xmax = ymax = -1e9
        for shape in self.shapes:
            bbox = self.canvas.bbox(shape["id"])
            if bbox:
                xmin = min(xmin, bbox[0]); ymin = min(ymin, bbox[1])
                xmax = max(xmax, bbox[2]); ymax = max(ymax, bbox[3])
        padding = 20
        xmin -= padding; ymin -= padding
        xmax += padding; ymax += padding
        svg = f'<svg width="{xmax - xmin}" height="{ymax - ymin}" ' \
              'namespace="http://www.w3.org/2000/svg" version="1.1">\n'
        svg += f'  <g transform="translate({-xmin}, {-ymin})">\n'
        for shape in self.shapes:
            bbox = self.canvas.bbox(shape["id"])
            if not bbox:
                continue
            stype = shape["type"]
            color = shape["color"]
            rgb = color if color.startswith('#') else "#000000"
            if stype == "Rectangle":
                svg += f'    <rect x="{bbox[0]-xmin}" y="{bbox[1]-ymin}" '
                svg += f'width="{bbox[2]-bbox[0]}" height="{bbox[3]-bbox[1]}" '
                svg += f'stroke="{rgb}" stroke-width="{self.stroke_scale.get()}" '
                svg += "fill='none' />\n"
            elif stype == "Circle":
                cx = (bbox[0] + bbox[2]) / 2 - xmin
                cy = (bbox[1] + bbox[3]) / 2 - ymin
                r = (bbox[2] - bbox[0]) / 2
                svg += f'    <circle cx="{cx}" cy="{cy}" r="{r}" '
                svg += f'stroke="{rgb}" stroke-width="{self.stroke_scale.get()}" '
                svg += "fill='none' />\n"
            elif stype == "Line":
                svg += f'    <line x1="{bbox[0]-xmin}" y1="{bbox[1]-ymin}" '
                svg += f'x2="{bbox[2]-xmin}" y2="{bbox[3]-ymin}" '
                svg += f'stroke="{rgb}" stroke-width="{self.stroke_scale.get()}" />\n'
            elif stype == "Arrow":
                svg += f'    <line x1="{bbox[0]-xmin}" y1="{bbox[1]-ymin}" '
                svg += f'x2="{bbox[2]-xmin}" y2="{bbox[3]-ymin}" '
                svg += f'stroke="{rgb}" stroke-width="{self.stroke_scale.get()}" '
                svg += "arrow='end' />\n"
        svg += "  </g>\n</svg>"
        filepath = filedialog.asksaveasfilename(
            title="Export SVG",
            defaultextension=".svg",
            filetypes=[("SVG files", "*.svg"), ("All files", "*.*")])
        if filepath:
            try:
                with open(filepath, 'w') as f:
                    f.write(svg)
                self.app.status_bar.config(text=f"SVG exported: {os.path.basename(filepath)}")
                messagebox.showinfo("Export SVG",
                                    f"Vector graphics exported to:\n{filepath}")
            except Exception as e:
                messagebox.showerror("Export Error",
                                      f"Failed to export SVG:\n{str(e)}")


def main():
    root = tk.Tk()
    root.title("Vector Graphics Test")
    root.geometry("800x600")
    module = VectorGraphicsModule(root, None)
    module.frame.pack(fill=tk.BOTH, expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()