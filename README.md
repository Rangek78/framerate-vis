# Frame rate visualizer
## Introduction
This project demonstrates how different frame rates affect the visual smoothness of animations in a GUI application. Three independent circles travel horizontally, each with a user-defined frame rate, allowing direct visual comparison.

## Requirements
- Python 3.8 or newer
- Tkinter (included with standard Python installations)

## Usage
1. Clone this repository
```bash
git clone https://github.com/Rangek78/framerate-vis
cd framerate-vis
```
2. Run the script
```bash
python main.py
```
or
```bash
uv run main.py
```

## How it works
The program uses Tkinter's `Canvas` widget to draw and animate circles by periodically updating their position. Each circle updates its position by using the `after()` method, which schedules callbacks based on the target frame rate.

The perceived motion depends on:
- The target frame rate
- The movement increment applied at each update

Although it may be tempting to assume that updates occur at perfectly regular intervals, this is not guaranteed. GUI applications are subject to OS scheduling and system load, which can introduce timing variations.

For this reason, object position is computed as a function of elapsed time rather than frame count. The horizontal position is given by:

```bash
x = speed * elapsed_time
```
which calculates the precise position of each circle in the canvas over time.

## Features
- Three independently animated circles
- Adjustable frame rates via spinboxes
- Global speed control via slider
- Real-time updates without restarting the application

## Limitations
- Tkinter is not designed for high-precision timing, so actual frame rates may vary depending on system load.

## Possible Improvements
- Display measured (actual) frame rate instead of target values
- Support vertical or diagonal motion
- Use a different GUI framework for higher timing accuracy
