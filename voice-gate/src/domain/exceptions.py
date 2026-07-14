

class InvalidSessionTransition(Exception):
    def __init__(self, current: str, attempted: str):
        super().__init__(f"Cannot transition session from {current} to {attempted}")
        self.current = current
        self.attempted = attempted