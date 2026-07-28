# voice_assistant
Оркестратор выполняет работу делегирования обязаностей 
Получает запрос о начале запуска сессии команды 
затем чанки с данными 
все отдает в STT сервис который возврощает текст 
на основе текста генерируется общая команла 
если текст метчиться с готовыми фразами по типу "громкость 50" то обходит
LLM модель и отдает в windows для выполнения команды 



Весь путь целиком, пронумерованно
gRPC NotifyWakeWord → presentation вызывает StartDialogSessionUseCase.execute(ref) → создаётся DialogSession(status=RECEIVING_AUDIO), сохраняется в IDialogSessionRepository
gRPC StreamAudio (много раз, по чанку) → presentation вызывает AppendAudioChunkUseCase.execute(ref, chunk) → каждый чанк форвардится в ISTTClient.send_audio_chunk
gRPC CloseSession → presentation вызывает только ProcessDialogSessionUseCase.execute(ref), дальше всё внутри него:
CloseDialogSessionUseCase → ISTTClient.close_and_transcribe → получаем TranscriptionResult, session.mark_transcribed(text), статус → PLANNING
ResolveCommandUseCase → ICommandResolver.resolve(transcript) → получаем Command, session.resolve_command(command), статус → EXECUTING
ExecuteCommandUseCase → ISkillsClient.execute(command) → получаем CommandResult, session.mark_executed(result) → ITTSClient.speak(result.message), статус → RESPONDING → DONE

Presentation-слой во всей этой цепочке трогает только StartDialogSessionUseCase, AppendAudioChunkUseCase и ProcessDialogSessionUseCase — три точки входа, ровно по числу RPC-методов в .proto. Всё остальное — внутренняя композиция, которую presentation не видит.

Это весь путь и вся абстракция. Что неясно или странно в этой карте — говори, разберём, прежде чем идти в реализацию хоть одного адаптера.