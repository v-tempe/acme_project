from datetime import date

from django.core.exceptions import ValidationError


MIN_AGE = 1
MAX_AGE = 120


def real_age(value: date) -> None:
    age = (date.today() - value).days / 365
    if age < MIN_AGE or age > MAX_AGE:
        raise ValidationError(
            f'Ожидается возраст от {MIN_AGE} года до {MAX_AGE} лет'
        )
