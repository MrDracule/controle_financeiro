
from datetime import date, timedelta

from django.db.models import Sum, Count
from django.utils import timezone
from django.utils.dateparse import parse_date

from apps.transactions.models import Transaction
from apps.cards.models import Card


def subtract_months(original_date, months):
    """Retorna uma data deslocada por meses, preservando o dia quando possível."""
    month_index = original_date.month - 1 - months
    year = original_date.year + month_index // 12
    month = month_index % 12 + 1

    import calendar
    day = min(original_date.day, calendar.monthrange(year, month)[1])

    return date(year, month, day)


def get_dashboard_data(
    selected_card_id=None,
    period="all",
    start_date=None,
    end_date=None,
):
    today = timezone.localdate()

    # Define o período selecionado
    filter_start = None
    filter_end = None
    filter_error = None

    if period == "this_month":
        filter_start = today.replace(day=1)
        filter_end = today

    elif period == "last_month":
        filter_end = today.replace(day=1) - timedelta(days=1)
        filter_start = filter_end.replace(day=1)

    elif period == "last_3_months":
        filter_start = subtract_months(today.replace(day=1), 2)
        filter_end = today

    elif period == "this_year":
        filter_start = date(today.year, 1, 1)
        filter_end = today

    elif period == "custom":
        filter_start = parse_date(start_date or "")
        filter_end = parse_date(end_date or "")

        if start_date and not filter_start:
            filter_error = "A data inicial informada é inválida."

        if end_date and not filter_end:
            filter_error = "A data final informada é inválida."

        if filter_start and filter_end and filter_start > filter_end:
            filter_error = "A data inicial não pode ser posterior à data final."
            filter_start = None
            filter_end = None

    elif period != "all":
        period = "all"

    # Consulta respeitando o período
    transactions = Transaction.objects.all()

    if filter_start:
        transactions = transactions.filter(date__gte=filter_start)

    if filter_end:
        transactions = transactions.filter(date__lte=filter_end)

    # Indicadores gerais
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

    total_transactions = transactions.aggregate(
        total=Count("id")
    )["total"]

    # Despesas gerais por cartão
    expenses_by_card = list(
        transactions
        .filter(transaction_type="expense")
        .values("card__name")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    # Cartões disponíveis
    cards = Card.objects.all().order_by("name")

    selected_card = None

    if selected_card_id:
        selected_card = cards.filter(id=selected_card_id).first()

    # Despesas por categoria, considerando o cartão selecionado
    category_transactions = transactions.filter(
        transaction_type="expense"
    )

    if selected_card:
        category_transactions = category_transactions.filter(
            card=selected_card
        )

    expenses_by_category = list(
        category_transactions
        .values("category__name", "category__color")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    selected_card_total = (
        category_transactions.aggregate(
            total=Sum("amount")
        )["total"] or 0
    )

    # Dados para o gráfico de categorias
    category_chart = {
        "labels": [
            item["category__name"]
            for item in expenses_by_category
        ],
        "values": [
            float(item["total"])
            for item in expenses_by_category
        ],
        "colors": [
            item["category__color"]
            for item in expenses_by_category
        ],
    }

    # Dados para o gráfico de cartões
    card_chart = {
        "labels": [
            item["card__name"]
            for item in expenses_by_card
        ],
        "values": [
            float(item["total"])
            for item in expenses_by_card
        ],
    }

    return {
        "total_expenses": total_expenses,
        "total_income": total_income,
        "balance": balance,
        "total_transactions": total_transactions,
        "expenses_by_category": expenses_by_category,
        "expenses_by_card": expenses_by_card,
        "category_chart": category_chart,
        "card_chart": card_chart,
        "cards": cards,
        "selected_card": selected_card,
        "selected_card_total": selected_card_total,
        "period": period,
        "start_date": start_date or "",
        "end_date": end_date or "",
        "filter_error": filter_error,
    }
