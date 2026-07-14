# voice-gate

Сервис голосового ввода. Слушает микрофон в фоне, детектирует wake word,
после срабатывания стримит аудио команды пользователя в `orchestrator`
по gRPC. Работает нативно на Windows (прямой доступ к аудиоустройству),
не контейнеризуется.

## Зона ответственности

- Захват аудио с микрофона (`sounddevice`, WASAPI на Windows)
- Детекция wake word (`openWakeWord`)
- Определение речи/тишины — voice activity detection (`Silero VAD`)
- Передача событий и аудиопотока в `orchestrator` через gRPC-клиент

Сервис ничего не решает про содержание команды и не хранит диалоговое
состояние — это зона ответственности `orchestrator`. Здесь только физика
захвата звука и его первичная сегментация на сессии.

## Архитектура

Clean architecture, слои разделены по зависимостям (`domain` не знает
про `application`/`infrastructure`, `application` не знает про транспорт):

```
src/
├── domain/            # entities, value objects, интерфейсы портов
├── application/        # use cases, зависят только от портов domain
├── infrastructure/     # реализации портов: sounddevice, openWakeWord,
│                        # Silero VAD, gRPC-клиент к orchestrator, IoC-контейнер
```

Ключевой use case — `RunVoiceSessionLoopUseCase`: один непрерывный цикл
чтения аудио с переключением режима «жду wake word» / «стримлю команду»,
без параллельных читателей одного потока микрофона.

## Конфигурация

Переменные окружения (см. `infrastructure/ioc/container.py:Settings`):

| Переменная                  | По умолчанию              | Описание                          |
|------------------------------|----------------------------|------------------------------------|
| `ORCHESTRATOR_ADDRESS`       | `localhost:50051`          | Адрес gRPC-сервера orchestrator    |
| `WAKE_WORD_MODEL_PATH`       | `models/hey_assistant.onnx`| Путь к модели openWakeWord         |
| `SAMPLE_RATE`                | `16000`                    | Частота дискретизации, Гц          |
| `CHANNELS`                   | `1`                        | Число каналов записи               |

## Запуск

Сервис - долгоживущий процесс без входящего порта.
На Windows запускается нативно (не в Docker) — регистрируется как служба
через NSSM или стартует напрямую:

```bash
poetry install
poetry run python -m infrastructure.main
```

## Тесты

пока нет но нужно написать

## Генерация protobuf/grpc кода

Контракт лежит в `proto/orchestrator.proto` в корне монорепо. Код
генерируется общим скриптом `scripts/generate_protos.sh` и попадает
в `src/infrastructure/grpc/protobufs/` - руками не редактируется.