# Python Monitor Brightness Controller

A lightweight Python GUI application for controlling external monitor brightness on Windows using Python and DDC/CI.

## Features

* Control external monitor brightness with a graphical slider
* Read the current monitor brightness
* Simple Tkinter-based GUI
* Windows desktop application
* Supports external monitors using DDC/CI

## Requirements

* Windows
* Python 3.x
* A monitor that supports DDC/CI

## Installation

Clone this repository or download the source code.

Install the required Python package:

```bash
pip install -r requirements.txt
```

## Usage

Run the Python application:

```bash
python brightness_controller.py
```

Use the brightness slider to increase or decrease the brightness of your external monitor.

## How It Works

The application uses **Tkinter** to create the graphical user interface and **screen-brightness-control** to communicate with the display and control its brightness.

The slider reads the selected brightness value and sends it to the monitor through the supported display control interface.

## YouTube Tutorial

🎥 Watch the full step-by-step tutorial:

**[Watch the Tutorial on YouTube](https://youtu.be/mq7XWgrzgTE)**

In this video, the Python code is explained line by line, including how the GUI, brightness slider, and monitor control work.

## License

MIT License
