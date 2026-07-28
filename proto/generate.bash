

# Generate orchestrator protos in orchestrator service SERVER

./venv/bin/python -m grpc_tools.protoc \
  -Iproto \
  --python_out=orchestrator/src/entrypoints/grpc/contracts \
  --pyi_out=orchestrator/src/entrypoints/grpc/contracts \
  --grpc_python_out=orchestrator/src/entrypoints/grpc/contracts \
  proto/orchestrator.proto


# Generate orchestrator protos in voice-gate  STUB

./venv/bin/python -m grpc_tools.protoc \
  -Iproto \
  --python_out=voice-gate/src/infrastructure/clients/contracts \
  --pyi_out=voice-gate/src/infrastructure/clients/contracts \
  --grpc_python_out=voice-gate/src/infrastructure/clients/contracts \
  proto/orchestrator.proto


# Generate STT protos in orchestrator  STUB

./venv/bin/python -m grpc_tools.protoc \
  -Iproto \
  --python_out=orchestrator/src/infrastructure/clients/contracts \
  --pyi_out=orchestrator/src/infrastructure/clients/contracts \
  --grpc_python_out=orchestrator/src/infrastructure/clients/contracts \
  proto/stt.proto


# Generate STT protos in orchestrator SERVER

./venv/bin/python -m grpc_tools.protoc \
  -Iproto \
  --python_out=stt/src/entrypoints/grpc/contracts \
  --pyi_out=stt/src/entrypoints/grpc/contracts \
  --grpc_python_out=stt/src/entrypoints/grpc/contracts \
  proto/stt.proto



# Generate Skills protos in orchestratpr  STUB

./venv/bin/python -m grpc_tools.protoc \
  -Iproto \
  --python_out=orchestrator/src/infrastructure/clients/contracts \
  --pyi_out=orchestrator/src/infrastructure/clients/contracts \
  --grpc_python_out=orchestrator/src/infrastructure/clients/contracts \
  proto/skills.proto


# Generate Skills protos in Skills SERVER

./venv/bin/python -m grpc_tools.protoc \
  -Iproto \
  --python_out=skills/src/presentation/grpc/schemas \
  --pyi_out=skills/src/presentation/grpc/schemas \
  --grpc_python_out=skills/src/presentation/grpc/schemas \
  proto/skills.proto
