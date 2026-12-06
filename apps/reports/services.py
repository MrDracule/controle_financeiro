
from django.db.models import Sum, Count
from django.utils.dateparse import parse_date

from apps.transactions.models import Transaction
from apps.cards.models import Card
from apps.categories.models import Category


def get_report_data(
    start_date="",
    end_date="",
    card_id="",
    category_id="",
    transaction_type="",
):
    # Consulta inicial
    transactions = Transaction.objects.select_related(
        "card",
        "category",
    ).all()

    filter_errors = []

    # Validar e aplicar data inicial
    parsed_start = parse_date(start_date) if start_date else None

    if start_date and not parsed_start:
        filter_errors.append("A data inicial informada é inválida.")

    # Validar e aplicar data final
    parsed_end = parse_date(end_date) if end_date else None

    if end_date and not parsed_end:
        filter_errors.append("A data final informada é inválida.")

    # Verificar intervalo de datas
    if parsed_start and parsed_end and parsed_start > parsed_end:
        filter_errors.append(
            "A data inicial não pode ser posterior à data final."
        )
        parsed_start = None
        parsed_end = None

    if parsed_start:
        transactions = transactions.filter(date__gte=parsed_start)

    if parsed_end:
        transactions = transactions.filter(date__lte=parsed_end)

    # Filtrar cartão
    selected_card_id = ""

    if card_id:
        try:
            selected_card_id = int(card_id)
            transactions = transactions.filter(card_id=selected_card_id)
        except (TypeError, ValueError):
            filter_errors.append("O cartão selecionado é inválido.")
            selected_card_id = ""

    # Filtrar categoria
    selected_category_id = ""

    if category_id:
        try:
            selected_category_id = int(category_id)
            transactions = transactions.filter(
                category_id=selected_category_id
            )
        except (TypeError, ValueError):
            filter_errors.append("A categoria selecionada é inválida.")
            selected_category_id = ""

    # Filtrar tipo de transação
    valid_types = ["expense", "income"]

    if transaction_type in valid_types:
        transactions = transactions.filter(
            transaction_type=transaction_type
        )
    elif transaction_type:
        filter_errors.append("O tipo de transação selecionado é inválido.")
        transaction_type = ""

    # Calcular totais
    total_expenses = (
        transactions
        .filter(transaction_type="expense")
        .aggregate(total=Sum("amount"))["total"] or 0
    )

    total_income = (
        transactions
        .filter(transaction_type="income")
        .aggregate(total=Sum("amount"))["total"] or 0
    )

    balance = total_income - total_expenses

    total_transactions = transactions.count()

    # Organizar transações
    transactions = transactions.order_by("-date", "-created_at")

    return {
        "transactions": transactions,
        "cards": Card.objects.all().order_by("name"),
        "categories": Category.objects.all().order_by("name"),

        "total_expenses": total_expenses,
        "total_income": total_income,
        "balance": balance,
        "total_transactions": total_transactions,

        "start_date": start_date,
        "end_date": end_date,
        "selected_card_id": selected_card_id,
        "selected_category_id": selected_category_id,
        "selected_type": transaction_type,

        "filter_errors": filter_errors,
    }
