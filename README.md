# OBS Automation Scheduler

A lightweight, robust Python service to automate starting and stopping OBS streams based on a precise schedule.

## Features

- **Time-Based Automation:** Triggers Start/Stop commands at exact times (down to the second).
- **Environment Security:** Uses `.env` files to keep OBS WebSocket passwords secure.
- **Auto-Reconnect:** Automatically attempts to re-establish a connection if OBS crashes or restarts.
- **Debounce Logic:** Prevents accidental double-triggering of commands within the same second.

## Prerequisites

- **Python 3.7+**
- **OBS Studio** (v28+ with WebSocket 5.x enabled)
  - *Note: If using OBS v27 or older, you must install the `obs-websocket` plugin manually.*

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/OzymandiasII/obs-scheduler.git](https://github.com/OzymandiasII/obs-scheduler.git)
    cd obs-scheduler
    ```

2.  **Create a Virtual Environment (Recommended):**
    ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

### 1. Enable WebSocket in OBS
1. Open **OBS Studio**.
2. Go to **Tools** > **WebSocket Server Settings**.
3. Check **Enable WebSocket server**.
4. Click **Show Connect Info** to see your Port (default `4455`) and generate a Password.

### 2. Set up Environment Variables
1. Create a file named `.env` in the project root folder.
2. Copy the contents from `.env.example` into `.env`.
3. Fill in your OBS password and IP address.

**Example `.env` file:**
```ini
OBS_HOST=localhost
OBS_PORT=4455
OBS_PASSWORD=change_me_to_your_password
