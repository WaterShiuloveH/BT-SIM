# Bluetooth Audio Receiver Simulator

This project simulates a **Bluetooth Audio Receiver** using a **FastAPI backend** and a **Next.js frontend**.  
It generates fake audio packets in real-time and visualizes them in the browser, including **waveform, latency, and buffer size**.  
No hardware required — fully simulated, ideal for portfolio/demo purposes.

---

## Features

- **Simulated Audio Packets**: Generates 512-sample packets every 50ms (~20 packets/sec)
- **Real-Time Streaming**: Sends packets to all connected WebSocket clients
- **Pause/Resume Control**: Frontend can pause/resume the stream
- **Visualization**:
  - Audio waveform (first 50 samples)
  - Buffer size indicator
  - Latency display
- **CORS Enabled**: Frontend can connect from any origin

---

## Tech Stack

- **Backend**: FastAPI, WebSockets, NumPy, asyncio
- **Frontend**: Next.js, React, TypeScript, react-chartjs-2, Chart.js, Tailwind CSS
- **Communication**: WebSocket for real-time streaming

---

```bash
project-root/
├── backend/
│   ├── main.py         # FastAPI backend with WebSocket simulation
│   └── venv/           # Python virtual environment (optional)
├── frontend/
│   ├── pages/          # Next.js pages
│   ├── components/     # React components
│   └── package.json    # Frontend dependencies
└── README.md           # This file
```

## Backend Setup

1. Navigate to the backend folder:

    ```bash
   cd backend
    ```

2. Create a virtual environment (optional but recommended):

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3. pip install fastapi uvicorn numpy
    ```bash
    pip install fastapi uvicorn numpy
    ```

4. Start the backend server:
    ```bash
    uvicorn main:app --reload
    ```

5. The backend runs at http://localhost:8000
    WebSocket endpoint: ws://localhost:8000/ws

6. start the server:
    ```bash
    uvicorn main:app --reload --host 0.0.0.0 --port 8000
    ```

## Frontend Setup
1. Install dependencies:
    ```bash
    npm install
    ```
2. Start the development server:
    ```bash
    npm run dev
    ```
3. Open your browser at http://localhost:3000

## Usage

- Open the frontend page in your browser

- The waveform, buffer size, and latency will update in real-time

- Use the Start/Pause button to control the simulation

- The data is fully simulated, no hardware needed