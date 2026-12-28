from datetime import date

class Book:
    def __init__(self, id, title, deadline, is_available, who_read, reserved_by = None):
        self.id = id
        self.title = title
        self.deadline = deadline
        self.is_available = is_available
        self.who_read = who_read
        self.reserved_by = reserved_by

    def __repr__(self):
        return f"id: {self.id}, title: {self.title}, deadline: {self.deadline}, is_available: {self.is_available}, who read: {self.who_read}, reserved_by: {self.reserved_by}"

    def delay(self):
        if self.is_available or not self.deadline:
            return 0
        due = date.fromisoformat(self.deadline) if isinstance(self.deadline, str) else self.deadline
        diff = (date.today() - due).days
        return max(0, diff)

    def calculate_fine(self, rate_per_day=0.50):
        return round(self.delay() * rate_per_day, 2)