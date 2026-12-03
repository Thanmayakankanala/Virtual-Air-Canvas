# Virtual Air Canvas

A touch-free drawing application built with Python, OpenCV, and MediaPipe Hands. Raise your index finger to draw in the air in front of your webcam.

## Features
- Live webcam hand tracking with 21 MediaPipe landmarks.
- Draw with the raised index finger; lower it to pause.
- Five selectable colors and adjustable brush size.
- Clear canvas and save drawings to PNG.
- Camera frames are processed locally; this app does not upload video.

## Requirements
- Python 3.10 or 3.11 recommended
- Webcam
- Windows, macOS, or Linux desktop

## Install and run
```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Install packages:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
Run:
```bash
python main.py
```
Choose another camera if needed:
```bash
python main.py --camera 1
```

## Controls
| Gesture/key | Action |
|---|---|
| Raise index finger | Draw |
| Lower index finger | Stop drawing |
| `1` | Purple |
| `2` | Cyan |
| `3` | Green |
| `4` | Red |
| `5` | White |
| `+` / `-` | Change brush size |
| `c` | Clear canvas |
| `s` | Save PNG in `output/` |
| `q` / `Esc` | Quit |

## How it works
1. OpenCV captures and horizontally flips the webcam frame.
2. MediaPipe Hands detects one hand and returns its 21 landmarks.
3. Landmark 8 (index fingertip) is converted to pixel coordinates.
4. The index finger is considered raised when its tip is above its PIP joint.
5. OpenCV draws smooth lines between successive fingertip positions and blends the drawing layer over the camera image.

## Troubleshooting
- If the webcam does not open, close other camera apps or try `--camera 1`.
- Improve lighting and keep your hand fully in view if tracking is unstable.
- If installation fails, create a fresh Python 3.10/3.11 virtual environment and reinstall.
- On macOS, grant camera permission to the terminal or Python app.

## GitHub upload
```bash
git init
git add .
git commit -m "Build real-time Virtual Air Canvas with OpenCV and MediaPipe"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Virtual-Air-Canvas.git
git push -u origin main
```
