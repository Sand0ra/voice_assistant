class DomainException(Exception):
    """Базовое исключение для всех доменных ошибок"""

    pass


class DomainValidationError(DomainException):
    """Ошибка валидации доменных объектов"""

    pass


class DomainRuleViolationError(DomainException):
    """Нарушение бизнес-правил"""

    pass


class DomainTypeError(DomainValidationError):
    """Ошибка создания доменных типов (Value Objects, Entities)"""

    pass


class BusinessRuleError(DomainRuleViolationError):
    """Нарушение конкретных бизнес-правил"""

    pass
