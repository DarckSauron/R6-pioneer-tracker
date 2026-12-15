# 🎯 R6 Pioneers Tracker

A lightweight, local progress tracker designed to help you unlock the **"Full Roster"** and **"Jack of All Trades"** achievements in **Rainbow Six Siege**.

Track your wins and matches/rounds played with the **original launch operators (Pathfinders / Pioneers)** through a clean, offline web interface. All progress is automatically saved locally on your PC.

---

## ✨ Features

* **Track up to 10 games/rounds per operator** with a simple click-to-toggle system:
  * 🟩 **Green:** Win
  * 🟥 **Red:** Played / Loss
  * ⬜ **Empty:** Not played
* **Automatic Local Saving:** Your progress is instantly stored in `datos.txt`, so you never lose your count.
* **One-Click Reset:** Easily clear all statistics with the **↺** button at the bottom of the page.
* **100% Offline & Safe:** Runs locally on your machine—no game memory reading, no overlays, and zero risk of bans.

---

## 🚀 How to Use

You can run the tracker either via the standalone executable (easiest) or directly from the Python source code.

### Option 1: Quick Start (Windows `.exe`)
*No Python installation required.*

1. Download **`R6 pioneer tracker.exe`** from the repository.
2. Place it in a dedicated folder (it will generate `datos.txt` in the same directory to save your progress).
3. Double-click **`R6 pioneer tracker.exe`** to launch it.
4. Your default browser will automatically open at `http://localhost:8000`.
5. To close the app, simply close the terminal/console window that opened with the executable.

### Option 2: Run from Source Code (Python)
*Recommended if you want to inspect or modify the code.*

1. Make sure you have **Python 3** installed.
2. Download or clone this repository and open the `R6 pioneers tracker codes` folder.
3. Open a terminal in that folder and run:
   ```bash
   python pioneros.py
   ```
4. The tracker will open automatically at **`http://localhost:8000`**.
5. To stop the local server, return to the terminal and press **`Ctrl + C`**.

---

## 🛡️ Operators Included

### ⚔️ Attackers
* Sledge, Thatcher, Ash, Thermite, Twitch, Montagne, Glaz, Fuze, Blitz and IQ.

### 🛡️ Defenders
* Smoke, Mute, Castle, Pulse, Doc, Rook, Kapkan, Tachanka, Jäger and Bandit.

---

## 📁 Project Structure

```text
R6-pioneer-tracker/
├── R6 pioneer tracker.exe         # Standalone Windows executable
├── R6 pioneers tracker codes/     # Source code folder
│   ├── pioneros.html              # Frontend user interface
│   ├── pioneros.py                # Local Python HTTP server & file handler
│   └── datos.txt                  # Auto-generated file storing your saved progress
└── README.md                      # Documentation
```

---

## 💡 Achievement Tips (Important!)

* **Play Quick Match (Avoid Ranked):** Ranked is currently bugged for this achievement because the queue is split into two modes (**Ranked Solo/Duo** and **Ranked Flex**), which prevents matches/rounds from tracking properly. Make sure to play **Quick Match** so your progress counts reliably.
* **Dying in a winning round still counts:** You **do not** need to survive until the end of a winning round for it to register—as long as your team wins the round with that operator, it counts toward the achievement.
* **Progress isn't immediate:** Ubisoft servers can delay registering your rounds, so it may take a few minutes before the achievement unlocks or your played/won rounds update on R6 Tracker.

---

## 📊 Recommended Companion Tool

To check your historical operator stats and see how many rounds or wins you already had before starting this tracker, it is highly recommended to use **[R6 Tracker](https://r6.tracker.network/)** alongside this app.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) — feel free to use, modify, and share it!
