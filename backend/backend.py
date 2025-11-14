# -*- coding: utf-8 -*-
from fastapi import FastAPI, HTTPException, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
# import asyncio
import time, io
import mainPatternPractice, GetExecutionData, GetMasterData

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model for response
class ExecutionResponse(BaseModel):
    exec_id: str
    exec_kind: str
    exec_status: str
    text_title: str
    text_whole: str
    text2speech_generator: str
    speaker_ja: str
    speaker_en: str
    ssml: str
    deliverable: str
    create_datetime: str
    update_datetime: str


speakers_data = [
    'en-US-JennyMultilingualNeural3',
    'en-US-JennyNeural'
    # ... (your other speakers)
]

class SpeakerData(BaseModel):
    title: str
    description: str
    pageCode: str
    randomSpeaker: bool
    selectedSpeaker: str
    # voice_name: str
    # lang_id: str
    # locale: str
    # disp_prio: int
    # lang_name: str
    # attribute: str


@app.get("/speakers_en")
async def get_speakers():
    speakers_data = GetMasterData.GetT2SVoices('en')

    print('speakers-100')
    print(speakers_data)

    return {"speakers": speakers_data}



@app.get("/download/{exec_id}")
async def download_file(exec_id: str):
    print('download-100')
    binary_data = GetExecutionData.GetObjectData(exec_id)
    print('download-200')
    if not binary_data:
        raise HTTPException(status_code=404, detail="File not found")

    return StreamingResponse(io.BytesIO(binary_data), media_type="application/octet-stream", headers={"Content-Disposition": f"attachment;filename={exec_id}.mp3"})


@app.get("/get_execution_data")
async def get_execution_data():
    data = GetExecutionData.GetExecutionData()

    print('get_execution_data-100')
    print(data)

    print('get_execution_data-100')
    print(jsonable_encoder(data))

    return JSONResponse(content=jsonable_encoder(data), status_code=200)


@app.post("/submit")
async def submit_data(data: dict):
    print('Received data from frontend:', data)
    # Process the data as needed

    time.sleep(3)

    if data["pageCode"]=="ptp":
        print('PatternPractice')
        print(type(data))
        mainPatternPractice.mainPatternPractice(data)

    if data["pageCode"]=="sdw":
        print('Shadowing')

    return {'message': 'Data received successfully'}


async def notify_frontend(websocket: WebSocket):
    # This is a placeholder function, replace it with your actual backend logic
    await websocket.send_text("Backend process completed!")


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await notify_frontend(websocket)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="backend", port=8765)
    # uvicorn.run("project_name.main:app", host="backend", port=8765, reload=True)
