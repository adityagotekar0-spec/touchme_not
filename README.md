# 🖐️ touchme_not

> Control your mouse with just your hand. No touching required.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=flat)
![MediaPipe](https://img.shields.io/badge/cvzone-HandTracking-orange?style=flat)

---

## 🚀 What is this?

**touchme_not** is a gesture-controlled mouse system that lets you control your cursor using hand gestures captured through your webcam — no mouse, no touchpad, just your hand.

Built with Python, OpenCV, and cvzone's Hand Tracking Module.

---

## ✋ Gesture Controls

| Gesture | Action |
|--------|--------|
| ✊ Fist (all fingers down) | Move cursor |
| ☝️ Index finger only | Left click |
| ✌️ Index + Middle finger | Right click |
| Any other gesture | Cursor follows hand (idle) |

---

## 🛠️ Tech Stack

| Library | Purpose |
|--------|---------|
| OpenCV | Webcam feed & frame processing |
| cvzone | Hand landmark detection & finger tracking |
| PyAutoGUI | Mouse control |
| NumPy | Coordinate smoothing |

---

## ⚙️ Installation

1. **Clone the repo**
```bash
git clone https://github.com/YourUsername/touchme_not.git
cd touchme_not
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run**
```bash
python main.py
```

---

## 🖥️ How it works

- Detects hand using cvzone (`detectionCon=0.8`)
- Tracks **palm center (landmark 9)** for stable cursor position even when fingers move
- Applies a **6-frame moving average smoother** to eliminate jitter
- Maps camera coordinates to screen with a **15% margin** on all sides for edge comfort
- **0.6s cooldown** between clicks to prevent accidental double-clicks
- Live HUD overlay shows current gesture state with color coding

---

## 📁 Project Structure

```
touchme_not/
│
├── main.py           # Entry point — all logic here
├── requirements.txt  # Dependencies
└── README.md         # You're here
```

---

## ⚠️ Notes

- Webcam must be accessible and not used by another app
- Works best in **good lighting** with a **plain background**
- `pyautogui.FAILSAFE` is disabled — move carefully near screen corners
- Press **Q** to quit

---

## 👨‍💻 Author

**DevAdi**  
[GitHub](https://github.com/DevAdi)

---

> *"Why touch your mouse when your hand is right there?"*
