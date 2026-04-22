DEFAULT_PORT = 8090
UPDATE_INTERVAL_MS = 1000

ACTION_PRIORITY = {
    "INFO": 1,
    "EOR": 2,
    "DCA": 3,
}

ACTION_UI = {
    "INFO": {
        "color": "#22c55e",
        "label": "INFO",
        "message": "시스템 정상 대기/주행",
        "description": "현재 시스템이 정상적으로 동작 중입니다.",
    },
    "EOR": {
        "color": "#eab308",
        "label": "EOR",
        "message": "전방 주시 필요",
        "description": "운전자 주의가 필요합니다.",
    },
    "DCA": {
        "color": "#ef4444",
        "label": "DCA",
        "message": "즉시 수동 인수",
        "description": "운전자 반응이 확인되지 않습니다.",
    },
}

REASON_TEXT = {
    "drowsy": "졸음 징후가 감지되었습니다.",
    "phone": "주의 분산이 감지되었습니다.",
    "unresponsive": "운전자 반응이 없습니다.",
    "unknown": "운전자 상태를 확인 중입니다.",
}

HMI_ACTION_BY_DRIVER_STATE = {
    "OK": "INFO",
    "WARNING": "EOR",
    "UNRESPONSIVE": "DCA",
}