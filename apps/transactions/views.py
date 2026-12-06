
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Transaction
from .forms import TransactionForm

from apps.cards.models import Card
from apps.categories.models import Category


def transaction_list(request):
    transactions = Transaction.objects.select_related(
        "card", "category"
    ).all()

    # Receber filtros
    card_id = request.GET.get("card")
    category_id = request.GET.get("category")
    transaction_type = request.GET.get("type")
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    # Filtrar por cartão
    if card_id:
        transactions = transactions.filter(card_id=card_id)

    # Filtrar por categoria
    if category_id:
        transactions = transactions.filter(category_id=category_id)

    # Filtrar por tipo
    if transaction_type:
        transactions = transactions.filter(
            transaction_type=transaction_type
        )

    # Filtrar por período
    if start_date:
        transactions = transactions.filter(date__gte=start_date)

    if end_date:
        transactions = transactions.filter(date__lte=end_date)

    return render(request, "transactions/transaction_list.html", {
        "transactions": transactions,
        "cards": Card.objects.all(),
        "categories": Category.objects.all(),

        # Manter filtros selecionados
        "selected_card": card_id,
        "selected_category": category_id,
        "selected_type": transaction_type,
        "selected_start_date": start_date,
        "selected_end_date": end_date,
    })


def transaction_create(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Transação cadastrada com sucesso!"
            )
            return redirect("transactions:list")
    else:
        form = TransactionForm()

    return render(request, "transactions/transaction_form.html", {
        "form": form,
        "title": "Adicionar transação",
    })


def transaction_update(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)

    if request.method == "POST":
        form = TransactionForm(request.POST, instance=transaction)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Transação atualizada com sucesso!"
            )
            return redirect("transactions:list")
    else:
        form = TransactionForm(instance=transaction)

    return render(request, "transactions/transaction_form.html", {
        "form": form,
        "title": "Editar transação",
    })


def transaction_delete(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)

    if request.method == "POST":
        transaction.delete()
        messages.success(
            request,
            "Transação excluída com sucesso!"
        )
        return redirect("transactions:list")

    return render(request, "transactions/transaction_confirm_delete.html", {
        "transaction": transaction,
    })