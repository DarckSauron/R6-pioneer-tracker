# R6 Pioneers Tracker

A simple local tracker for the **original Rainbow Six Siege launch operators (Pioneers)**.

Track wins and games played for each operator through a clean and intuitive interface. All progress is automatically saved locally in the `datos.txt` file.

## Features

- Track up to **10 games per operator**.
- 🟩 **Green:** Win.
- 🟥 **Red:** Played (Loss).
- ⬜ **Empty:** Not played.
- Automatic progress saving.
- Reset all statistics with a single click.
- Fully offline functionality using a local Python server.

## Operators Included

### Attackers

Sledge, Thatcher, Ash, Thermite, Twitch, Montagne, Glaz, Fuze, Blitz, IQ and Recruit.

### Defenders

Smoke, Mute, Castle, Pulse, Doc, Rook, Kapkan, Tachanka, Jäger, Bandit and Recruit.

## How to Use

1. Make sure you have **Python** installed.

2. Open a terminal in the project folder (You can use Visual Studio Code).

3. Start the local server by running:

   ```bash
   python pioneros.py
   ```

4. The page will automatically open in your browser at:

   [**http://localhost:8000**](http://localhost:8000)

5. Click the boxes to mark wins and losses.

6. Use the **↺ button** at the bottom of the page to reset all statistics.

## How to Stop the Server

1. Go back to the terminal where the Python server is running.
2. Press **`Ctrl + C`**.
3. The server will stop, and you can safely close the terminal.

**Note:** Your progress is automatically saved in `datos.txt`, so stopping the server won't delete your statistics.

## Project Structure

| File            | Description                  |
| --------------- | ---------------------------- |
| `pioneros.html` | Frontend and user interface. |
| `pioneros.py`   | Local Python server.         |
| `datos.txt`     | Stores your saved progress.  |

## License

Feel free to use, modify and share this project!
