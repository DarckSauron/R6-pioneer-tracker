# 🎯 R6 Pioneers Tracker

A lightweight, local progress tracker designed to help you unlock the **"Full Roster"** and **"Jack of All Trades"** achievements in **Rainbow Six Siege**.

Track your wins and matches/rounds played with the **original launch operators (Pathfinders / Pioneers)** through a clean, offline web interface. All progress is automatically saved locally on your PC.

---

## ✨ Features

* **Track up to 10 games/rounds per operator** with a simple click-to-toggle system:
  * 🟩 **Green:** Win
  * 🟥 **Red:** Played / Loss
  * ⬜ **Empty:** Not played
* **Quick editing:** left-click a box to cycle its state (Empty → Win → Loss), right-click it to clear it instantly, or use the **✕** button on an operator card to clear all of that operator's games.
* **Live statistics:**
  * Per operator: record (W/L) and win rate.
  * Per side (Attackers / Defenders): games played, record, win rate and operators completed.
  * Overall: total games out of 200, global record, win rate and operators completed (10/10 games).
  * Operators with all 10 games logged are highlighted with a green edge.
* **Automatic Local Saving:** Your progress is instantly stored in `datos.txt`, so you never lose your count. A status badge at the top right shows whether the last save succeeded.
* **Safe Reset:** The **Reset All** button at the bottom asks for a second click to confirm, so you can't wipe your progress by accident.
* **100% Offline & Safe:** Runs locally on your machine—no game memory reading, no overlays, and zero risk of bans.

---

## 🚀 How to Use

You can run the tracker either via the standalone executable (easiest) or directly from the Python source code.

### Option 1: Quick Start (Windows `.exe`)
*No Python installation required.*

1. Download **`R6 Pioneer Tracker.exe`** from the `Tracker` folder of this repository.
2. Place it in a dedicated folder. On first launch it creates **`datos.txt` in the same folder as the `.exe`** to save your progress, so your data survives closing the app and restarting your PC.
3. Double-click **`R6 Pioneer Tracker.exe`** to launch it.
4. Your default browser will automatically open at `http://localhost:8000`.
5. To close the app, simply close the terminal/console window that opened with the executable.

> **Tip:** If you move the `.exe` to another folder, move `datos.txt` with it. If the folder doesn't allow writing (for example `Program Files`), the progress is saved in `%APPDATA%\R6PionerosTracker` instead; the console shows the exact path on startup.

### Option 2: Run from Source Code (Python)
*Recommended if you want to inspect or modify the code.*

1. Make sure you have **Python 3** installed.
2. Download or clone this repository and open the `Codes` folder.
3. Open a terminal in that folder and run:
   ```bash
   python pioneros.py
   ```
4. The tracker will open automatically at **`http://localhost:8000`**.
5. To stop the local server, return to the terminal and press **`Ctrl + C`**.

### Troubleshooting

* **Only one copy at a time:** the tracker always uses port `8000`. If another copy of the tracker is already running (for example an old `.exe` left open in the background), the new one closes it automatically and takes its place. If the port is used by a different program, the tracker won't touch it and will tell you so in the console.
* **Changes to the page not showing:** the server tells the browser not to cache anything, so a normal refresh (`F5`) is enough. If you are upgrading from an older version, do one hard refresh (`Ctrl + F5`) the first time.

---

## 🛡️ Operators Included

20 operators in total (10 per side, 100 games per side, 200 games overall). The Recruits are not included.

### ⚔️ Attackers
* Sledge, Thatcher, Ash, Thermite, Twitch, Montagne, Glaz, Fuze, Blitz and IQ.

### 🛡️ Defenders
* Smoke, Mute, Castle, Pulse, Doc, Rook, Kapkan, Tachanka, Jäger and Bandit.

---

## 📁 Project Structure

```text
R6-pioneer-tracker/
├── Tracker/                       # Ready-to-use version
│   ├── R6 Pioneer Tracker.exe     # Standalone Windows executable
│   └── datos.txt                  # Saved progress (created next to the .exe)
├── Codes/                         # Source code folder
│   ├── pioneros.html              # Frontend user interface
│   ├── pioneros.py                # Local Python HTTP server & file handler
│   ├── R6.ico                     # Page and window icon
│   └── datos.txt                  # Auto-generated file storing your saved progress
├── LICENSE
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
