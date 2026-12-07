

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(
    title="ClipMaster AI",
    description="AI-powered video clipping assistant",
    version="1.0.0"
)

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>ClipMaster AI</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #10101c;
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 50px 15px;
            }
            h1 { color: #9b87ff; }
            .card {
                background: #202035;
                padding: 25px;
                border-radius: 15px;
                max-width: 450px;
                margin: 30px auto;
            }
            p { color: #ccccdd; line-height: 1.6; }
        </style>
    </head>
    <body>
        <h1>ClipMaster AI</h1>
        <div class="card">
            <h2>Your AI Video Clipping Assistant</h2>
            <p>Turn long videos into engaging short clips.</p>
            <p>Telegram bot and video processing coming soon.</p>
            <p>Status: Online foundation</p>
        </div>
    </body>
    </html>
    """

@app.get("/health")
async def health():
    return {"status": "online", "app": "ClipMaster AI"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
