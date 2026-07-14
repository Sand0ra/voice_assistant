from enum import Enum

class AudioSessionStatus(str, Enum):
    IDLE = "idle"           # сервис слушает в фоне, ждёт wake word
    TRIGGERED = "triggered" # wake word сработал
    STREAMING = "streaming" # стримим команду пользователя дальше в STT
    COMPLETED = "completed" # сессия завершена (тишина/таймаут)
    ABORTED = "aborted"     # прервано (ошибка/отмена)
