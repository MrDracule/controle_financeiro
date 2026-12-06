
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Card
from .forms import CardForm


def card_list(request):
    cards = Card.objects.all()

    return render(request, "cards/card_list.html", {
        "cards": cards,
    })


def card_create(request):
    if request.method == "POST":
        form = CardForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Cartão cadastrado com sucesso!")
            return redirect("cards:list")

    else:
        form = CardForm()

    return render(request, "cards/card_form.html", {
        "form": form,
        "title": "Adicionar cartão",
    })


def card_update(request, pk):
    card = get_object_or_404(Card, pk=pk)

    if request.method == "POST":
        form = CardForm(request.POST, instance=card)

        if form.is_valid():
            form.save()
            messages.success(request, "Cartão atualizado com sucesso!")
            return redirect("cards:list")

    else:
        form = CardForm(instance=card)

    return render(request, "cards/card_form.html", {
        "form": form,
        "title": "Editar cartão",
    })


def card_delete(request, pk):
    card = get_object_or_404(Card, pk=pk)

    if request.method == "POST":
        card.delete()
        messages.success(request, "Cartão excluído com sucesso!")
        return redirect("cards:list")

    return render(request, "cards/card_confirm_delete.html", {
        "card": card,
    })
