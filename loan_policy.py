from datetime import date, timedelta


class LoanPolicy:
    def __init__(
        self,
        loan_days: int = 14,
        extension_days: int = 7,
        max_renewals: int = 2,
    ):
        if loan_days <= 0 or extension_days <= 0:
            raise ValueError("Срок выдачи и срок продления должны быть положительными")
        if max_renewals < 0:
            raise ValueError("Лимит продлений не может быть отрицательным")

        self.loan_days = loan_days
        self.extension_days = extension_days
        self.max_renewals = max_renewals

    def calculate_due_date(self, borrowed_on: date) -> date:
        return borrowed_on + timedelta(days=self.loan_days)

    def renew_due_date(
        self,
        due_date: date,
        renewals_count: int,
        today: date,
        has_reservation: bool = False,
    ) -> date:
        if today > due_date:
            raise ValueError("Просроченную выдачу нельзя продлить")
        if has_reservation:
            raise ValueError("На книгу есть активная бронь")
        if renewals_count >= self.max_renewals:
            raise ValueError("Достигнут лимит продлений")

        return due_date + timedelta(days=self.extension_days)