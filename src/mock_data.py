import time
from constants import HMI_ACTION_BY_DRIVER_STATE, REASON_TEXT, ACTION_UI

MOCK_SEQUENCE = [
    {
        "lkas_mode": "ON_ACTIVE",
        "driver_state": "OK",
        "current_manoeuvre_type": "CURVE_FOLLOW",
        "next_manoeuvre_type": "NONE",
        "reason": "unknown",
        "command_text": "시스템 정상 대기/주행",
    },
    {
        "lkas_mode": "ON_ACTIVE",
        "driver_state": "WARNING",
        "current_manoeuvre_type": "CURVE_FOLLOW",
        "next_manoeuvre_type": "LANE_CHANGE",
        "reason": "drowsy",
        "command_text": "전방 주시 필요",
    },
    {
        "lkas_mode": "ON_ACTIVE",
        "driver_state": "WARNING",
        "current_manoeuvre_type": "TURN",
        "next_manoeuvre_type": "NONE",
        "reason": "phone",
        "command_text": "핸들을 잡아주세요",
    },
    {
        "lkas_mode": "ON_ACTIVE",
        "driver_state": "UNRESPONSIVE",
        "current_manoeuvre_type": "CURVE_FOLLOW",
        "next_manoeuvre_type": "NONE",
        "reason": "unresponsive",
        "command_text": "즉시 수동 인수",
    },
]

def get_mock_status():
    idx = int(time.time() / 5) % len(MOCK_SEQUENCE)
    item = MOCK_SEQUENCE[idx].copy()

    hmi_action = HMI_ACTION_BY_DRIVER_STATE[item["driver_state"]]
    item["hmi_action"] = hmi_action
    item["reason_text"] = REASON_TEXT[item["reason"]]
    item["ui"] = ACTION_UI[hmi_action]
    item["timestamp"] = time.strftime("%Y-%m-%d %H:%M:%S")

    return item