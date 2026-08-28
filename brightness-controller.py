import tkinter as tk
from tkinter import ttk
import screen_brightness_control as sbc

class DesktopBrightnessApp:
    """
    A modern, lightweight GUI application to control external 
    desktop monitor brightness on Windows using Python and DDC/CI.
    """
    def __init__(self, main_window):
        self.window = main_window
        self.window.title("Display Brightness Controller")
        self.window.geometry("360x140")
        self.window.resizable(False, False)
        
        # Retrieve starting brightness level
        self.current_brightness = self.get_initial_brightness()
        
        # Build user interface components
        self.setup_ui_components()

    def get_initial_brightness(self):
        """Fetch current display brightness on startup."""
        try:
            return sbc.get_brightness(display=0)[0]
        except Exception:
            return 50

    def on_slider_move(self, value):
        """Callback function triggered on slider movement."""
        brightness_val = int(float(value))
        self.status_label.config(text=f"Brightness: {brightness_val}%")
        
        try:
            sbc.set_brightness(brightness_val)
        except Exception as err:
            print(f"[DDC/CI Hardware Error]: {err}")

    def setup_ui_components(self):
        """Construct GUI layout with modern label and slider widgets."""
        # Application Header
        header_title = tk.Label(
            self.window, 
            text="Desktop Display Control", 
            font=("Segoe UI", 11, "bold")
        )
        header_title.pack(pady=(12, 2))

        # Dynamic Brightness Percentage Readout
        self.status_label = tk.Label(
            self.window, 
            text=f"Brightness: {self.current_brightness}%", 
            font=("Segoe UI", 10)
        )
        self.status_label.pack(pady=2)

        # Smooth Interactive Slider
        self.brightness_slider = ttk.Scale(
            self.window,
            from_=5,
            to=100,
            orient="horizontal",
            command=self.on_slider_move
        )
        self.brightness_slider.set(self.current_brightness)
        self.brightness_slider.pack(pady=12, fill="x", padx=25)

if __name__ == "__main__":
    app_root = tk.Tk()
    app_instance = DesktopBrightnessApp(app_root)
    app_root.mainloop()