from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import numpy as np
import time

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "BT is running!"}

# Allow Next.js frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

clients = set()
buffer = []

def generate_audio_packet(seq, packet_size=512):
    """Simulate audio packet"""
    data = np.random.randint(-32768, 32767, packet_size).tolist()
    return {
        "seq": seq,
        "timestamp": time.time(),
        "data": data
    }

async def packet_generator():
    seq = 0
    while True:
        pkt = generate_audio_packet(seq)
        buffer.append(pkt)
        # Simulate buffer limit
        if len(buffer) > 50:
            buffer.pop(0)
        # Send latest buffer size to all connected websockets
        for ws in list(clients):
            try:
                await ws.send_json({
                    "buffer_size": len(buffer),
                    "seq": pkt["seq"],
                    "latency": round((time.time() - pkt["timestamp"])*1000, 2)
                })
            except:
                clients.remove(ws)
        seq += 1
        await asyncio.sleep(0.05)  # 20 packets/sec

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(packet_generator())

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            await ws.receive_text()  # Keep connection alive
    except:
        clients.remove(ws)