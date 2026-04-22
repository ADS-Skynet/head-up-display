🚗 DCAS HUD Viewer (Mock)

A lightweight web-based HUD (Head-Up Display) prototype for DCAS (Driver Control Assistance System).

This project visualizes driver state, system mode, and HMI actions (INFO / EOR / DCA) based on mock data.

📌 Overview

This HUD is designed based on DCAS HMI principles:

Priority-based warning system (DCA > EOR > INFO)
Clear driver responsibility indication
Separation of current / next manoeuvre
Context-aware guidance (reason-based messages)
Standard color coding (Green / Yellow / Red)
🧩 Features
Real-time HUD visualization (mock data)
Driver state classification:
OK
WARNING
UNRESPONSIVE
HMI action mapping:
INFO
EOR (Eyes on Road)
DCA (Driver Control Action)
System mode display:
OFF
ON_INACTIVE
ON_PASSIVE
ON_ACTIVE
Current / Next manoeuvre visualization
Context-aware messages (drowsy, phone, etc.)
Color-based alert system
Blinking critical warning (DCA)
🗂 Project Structure

hud-viewer/
├── pyproject.toml
└── src/
  ├── init.py
  ├── constants.py
  ├── mock_data.py
  ├── run.py
  └── viewer.html

⚙️ Requirements
Python 3.10+
Flask

설치:

pip install flask

🚀 How to Run
JetRacer 접속

ssh baek@jetracer

서버 실행

cd ~/hud/hud-viewer
python src/run.py

정상 출력:

Running on http://127.0.0.1:8090

브라우저 접속

http://192.168.86.51:8090

또는 (VS Code 사용 시)

http://localhost:8090

🔁 Development Workflow
코드 수정 (constants.py, mock_data.py, viewer.html)
저장
브라우저 새로고침 (Ctrl + Shift + R)

Flask debug 모드라 자동 반영됨

🧪 API

Health 확인

GET /health

응답:
OK

상태 확인

GET /api/status

예시:

{
"lkas_mode": "ON_ACTIVE",
"driver_state": "WARNING",
"hmi_action": "EOR",
"current_manoeuvre_type": "CURVE_FOLLOW",
"next_manoeuvre_type": "LANE_CHANGE",
"reason": "drowsy",
"command_text": "전방 주시 필요"
}

🧠 HMI Logic

Driver State → Action

OK → INFO
WARNING → EOR
UNRESPONSIVE → DCA

Priority

DCA > EOR > INFO

Color

INFO → Green
EOR → Yellow
DCA → Red