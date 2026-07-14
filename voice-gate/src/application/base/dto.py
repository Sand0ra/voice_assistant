from dataclasses import dataclass, fields


@dataclass
class DTO:
    @classmethod
    def safe_init(cls, **kwargs):
        fields_name = [field.name for field in fields(cls)]
        filtered_data = {
            key: value for key, value in kwargs.items() if key in fields_name
        }
        return cls(**filtered_data)
