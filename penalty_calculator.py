from datetime import date


class PenaltyCalculator:
    def __init__(self, daily_rate: int = 10):
        if daily_rate < 0:
            raise ValueError("Ставка штрафа не может быть отрицательной")

        self.daily_rate = daily_rate

    def calculate_overdue_days(self, due_date: date, returned_on: date) -> int:
        return max(0, (returned_on - due_date).days)

    def calculate_penalty(self, due_date: date, returned_on: date) -> int:
        return self.calculate_overdue_days(due_date, returned_on) * self.daily_rate