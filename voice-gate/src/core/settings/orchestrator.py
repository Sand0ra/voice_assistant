from dataclasses import dataclass


@dataclass
class OrchestratorConfig:
    address: str = "localhost:50051"
    wake_word_model_path: str = "hey_jarvis_v0.1"
