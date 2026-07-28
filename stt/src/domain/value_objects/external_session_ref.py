from dataclasses import dataclass

from domain.common.value_objects.base import ValueObject


@dataclass(frozen=True, slots=True, repr=False)
class ExternalSessionRef(ValueObject):
    ref_id: str
