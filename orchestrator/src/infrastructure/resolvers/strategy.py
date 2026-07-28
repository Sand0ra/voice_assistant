import re
from typing import Callable

from domain.interfaces.resolvers.strategy import ICommandResolverStrategy
from domain.value_objects.command import Command, IntentType


class RegexCommandResolverStrategy(ICommandResolverStrategy):
    def __init__(self):
        # Разделители составных команд (и, потом, а затем, запятые)
        self.split_pattern = re.compile(r"(?i)\b(?:\s+и\s+|\s+а\s+затем\s+|\s+потом\s+|,)\b")
        
        # Реестр паттернов для всех быстрых интентов
        self.patterns: list[tuple[re.Pattern, Callable[[re.Match, str], Command]]] = [
            (
                # LAUNCH_APP
                re.compile(r"(?i)\b(?:открой|запусти|включи)\s+(.+)$"),
                self._extract_launch_app
            ),
            (
                # CLOSE_APP
                re.compile(r"(?i)\b(?:закрой|выключи|убей|останови)\s+(.+)$"),
                self._extract_close_app
            ),
            (
                # SET_VOLUME
                re.compile(r"(?i)\b(?:громкость|звук)(?:\s+(?:на|сделай|поставь))?\s*(\d+)\b"),
                self._extract_volume
            ),
            (
                # SET_BRIGHTNESS
                re.compile(r"(?i)\bяркость(?:\s+(?:на|сделай|поставь|экрана))?\s*(\d+)\b"),
                self._extract_brightness
            ),
            (
                # SEARCH_FILES
                re.compile(r"(?i)\b(?:найди|поищи)\s+(?:файл\s+|документ\s+|папку\s+)?(.+)$"),
                self._extract_search_files
            )
        ]

    async def try_match(self, transcript: str) -> list[Command] | None:
        if not transcript:
            return None
            
        commands: list[Command] = []
        
        # Убираем вводные слова, чтобы они не мешали регуляркам
        clean_transcript = re.sub(r"(?i)\b(?:сперва|сначала|пожалуйста)\b", "", transcript).strip()
        
        # Бьем на куски: "открой хром и погода на завтра" -> ["открой хром", "погода на завтра"]
        phrase_parts = self.split_pattern.split(clean_transcript)
        
        for part in phrase_parts:
            part = part.strip()
            if not part:
                continue
                
            matched_any = False
            
            # Проверяем кусок по всем паттернам
            for pattern, extractor in self.patterns:
                match = pattern.search(part)
                if match:
                    # Если нашли совпадение — генерируем команду и идем к следующему куску
                    command = extractor(match, part)
                    commands.append(command)
                    matched_any = True
                    break 
            
            # КРИТИЧЕСКАЯ ЛОГИКА "ВСЁ ИЛИ НИЧЕГО":
            # Если хотя бы один кусок фразы не подошел ни под одну регулярку, 
            # мы бракуем весь разбор и возвращаем None. 
            if not matched_any:
                return None
                
        return commands if commands else None

    # --- Экстракторы ---
    # Обрати внимание: parameters типизирован как dict[str, str] в твоем датаклассе, 
    # поэтому цифры тоже передаем как строки.

    def _extract_launch_app(self, match: re.Match, raw_part: str) -> Command:
        return Command(
            intent=IntentType.LAUNCH_APP,
            parameters={"app_name": match.group(1).strip().lower()},
            confidence=1.0,
            raw_transcript=raw_part
        )

    def _extract_close_app(self, match: re.Match, raw_part: str) -> Command:
        return Command(
            intent=IntentType.CLOSE_APP,
            parameters={"app_name": match.group(1).strip().lower()},
            confidence=1.0,
            raw_transcript=raw_part
        )

    def _extract_volume(self, match: re.Match, raw_part: str) -> Command:
        level = match.group(1)
        return Command(
            intent=IntentType.SET_VOLUME,
            parameters={"level": level},
            confidence=1.0,
            raw_transcript=raw_part
        )

    def _extract_brightness(self, match: re.Match, raw_part: str) -> Command:
        level = match.group(1)
        return Command(
            intent=IntentType.SET_BRIGHTNESS,
            parameters={"level": level},
            confidence=1.0,
            raw_transcript=raw_part
        )

    def _extract_search_files(self, match: re.Match, raw_part: str) -> Command:
        return Command(
            intent=IntentType.SEARCH_FILES,
            parameters={"query": match.group(1).strip().lower()},
            confidence=1.0,
            raw_transcript=raw_part
        )
