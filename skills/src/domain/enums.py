from enum import StrEnum


class IntentType(StrEnum):
    LAUNCH_APP = "launch_app"
    CLOSE_APP = "close_app"
    SET_VOLUME = "set_volume"
    SET_BRIGHTNESS = "set_brightness"
    SEARCH_FILES = "search_files"
