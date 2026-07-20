from .models import Denomination


def calculate_denominations(balance):
    """
    Calculate the denominations to return as change.

    Returns:
        result -> list of dictionaries
        remaining -> amount that couldn't be returned
    """

    balance = int(round(balance))

    result = []

    denominations = Denomination.objects.all().order_by("-value")

    for note in denominations:

        if balance <= 0:
            break

        note_value = note.value
        available = note.available_count

        required = balance // note_value

        if required == 0:
            continue

        given = min(required, available)

        if given > 0:

            result.append({
                "value": note_value,
                "count": given
            })

            balance -= given * note_value

    return result, balance