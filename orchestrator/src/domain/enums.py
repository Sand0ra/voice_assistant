from enum import StrEnum




class DialogSessionStatus(StrEnum):
    RECEIVING_AUDIO = "receiving_audio"  # Идет стриминг чанков от voice-gate
    TRANSCRIBING = "transcribing"  # Аудио закрыто, ждем ответа от STT
    COMMAND_RESOLVED = "command_resolved"  # Текст получен, команда/интент определен
    EXECUTING = "executing"  # Выполняется быстрая команда (Skill) или LLM
    RESPONDING = "responding"  # Генерируется/отправляется TTS ответ
    COMPLETED = "completed"  # Успешно завершено
    FAILED = "failed"  # Произошла ошибка


class IntentType(StrEnum):
    LAUNCH_APP = "launch_app"
    CLOSE_APP = "close_app"
    SET_VOLUME = "set_volume"
    SET_BRIGHTNESS = "set_brightness"
    SEARCH_FILES = "search_files"
    GENERAL_QUERY = "general_query"
    UNKNOWN = "unknown"
