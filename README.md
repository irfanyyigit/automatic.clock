# Soft Clock Screensaver

---

## Description

A minimalist and elegant desktop screensaver application that displays the current time in a soft, full-screen environment. This application is designed to create a distraction-free, visually appealing clock display with smooth fade-in animation and professional typography.

The Soft Clock Screensaver combines functionality with aesthetic design, featuring a dark theme with a large, easy-to-read digital clock display. The application provides a clean interface suitable for use as a screensaver, ambient display, or desktop clock utility with a professional appearance and smooth visual effects.

The primary objective of this project is to provide users with a simple yet sophisticated screensaver application that displays time with elegant animations and a distraction-free environment, perfect for home offices, presentation displays, or ambient computer aesthetics.

---

## Technologies

The following technologies and libraries were utilized in the development of this application:

- **Python 3.8+** - Programming language and runtime
- **CustomTkinter** - Modern GUI framework for Python
- **Time Module** - System time and formatting utilities

---

## Features

- **Full-screen Display** - Maximized window for immersive viewing experience
- **Large Digital Clock** - Clear, readable time display with DS-Digital font
- **Smooth Fade-in Animation** - Gradual transparency transition for visual appeal
- **Dark Theme** - Professional dark appearance with blue accent color
- **Real-time Updates** - Clock refreshes every second with current system time
- **Keyboard Exit** - Press Escape key to exit screensaver mode
- **Minimalist Design** - Distraction-free interface focusing on time display
- **System Integration** - Runs natively on the desktop environment

---

## System Requirements

- **Python** - Version 3.8 or higher
- **Operating System** - Windows, macOS, or Linux with graphical interface
- **Display** - Monitor or screen capable of full-screen display
- **Memory** - Minimal resource requirements

---

## Installation

Getting started with Soft Clock Screensaver is straightforward:

1. **Ensure Python is installed** - Download from https://www.python.org/ (version 3.8 or higher)
2. **Clone or download** this repository to your computer
3. **Navigate** to the project folder in your terminal or command prompt
4. **Install dependencies** by running:
   ```
   pip install customtkinter
   ```
5. **Run the application**:
   ```
   python main.py
   ```

---

## Usage

Using Soft Clock Screensaver is simple:

1. **Execute** the application by running the Python script
2. **Wait** for the fade-in animation to complete
3. **Observe** the current time displayed in large, clear digits
4. **Watch** the time update in real-time every second
5. **Exit** by pressing the Escape key on your keyboard

---

## Control Keys

| Key | Function |
|-----|----------|
| **Escape** | Exit full-screen screensaver mode |

---

## How It Works

The Soft Clock Screensaver operates through the following process:

1. **Initialization** - Application starts in full-screen mode with transparent background
2. **Theme Configuration** - Dark theme with blue accent colors is applied
3. **Clock Label Creation** - Large DS-Digital font label is created for time display
4. **Fade-in Animation** - Window gradually becomes visible over approximately 1 second
5. **Real-time Updates** - Clock updates every 1000 milliseconds with current system time
6. **Event Handling** - Escape key press terminates the application
7. **Continuous Display** - Application maintains full-screen display until user exits

---

## Customization

Users can modify the application by editing the Python file:

- **Font Size** - Change the font size value (currently 200)
- **Font Style** - Replace "DS-Digital" with other system fonts
- **Theme** - Modify appearance mode ("light" or "dark")
- **Color Scheme** - Change accent color from "blue" to other options
- **Update Interval** - Adjust millisecond value for refresh rate
- **Fade Speed** - Modify the alpha increment value for animation speed

---

## Theme Options

Available appearance modes:
- **dark** - Professional dark background (default)
- **light** - Light background option

Available color themes:
- **blue** - Blue accent color (default)
- **green** - Green accent option
- **dark-blue** - Dark blue accent option

---

## Operating System Compatibility

| Platform | Support | Status |
|----------|---------|--------|
| Windows | Windows 10/11 | Fully Supported |
| macOS | macOS 10.14+ | Fully Supported |
| Linux | Ubuntu, Fedora, Debian | Fully Supported |

---

## Performance Notes

- **Lightweight** - Minimal CPU and memory usage
- **Battery Efficient** - Low power consumption suitable for laptops
- **Smooth Animation** - 60+ FPS capability for seamless display
- **Full-screen Optimized** - Efficient full-screen rendering

---

## Use Cases

- **Desktop Screensaver** - Automatic display when system is idle
- **Presentation Display** - Large clock for conference rooms or presentations
- **Ambient Display** - Background display in offices or studios
- **Sleep Timer Display** - Simple clock for bedroom or relaxation areas
- **Information Display** - Kiosk or public display applications

---

## Troubleshooting

**Application does not start:**
- Ensure Python 3.8 or higher is installed
- Verify CustomTkinter is properly installed via pip

**Full-screen not working:**
- Check display resolution settings
- Try restarting the application

**Time not updating:**
- Verify system time is correctly set
- Restart the application

**Fade animation too fast or slow:**
- Adjust the sleep interval in the fade_in() function

---

## Author

Developed for minimalist screensaver and desktop clock applications

---

## License

This project is open source and available for educational and personal use.
