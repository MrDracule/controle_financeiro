
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Category
from .forms import CategoryForm


def category_list(request):
    categories = Category.objects.all()

    return render(request, "categories/category_list.html", {
        "categories": categories,
    })


def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Categoria cadastrada com sucesso!")
            return redirect("categories:list")
    else:
        form = CategoryForm()

    return render(request, "categories/category_form.html", {
        "form": form,
        "title": "Adicionar categoria",
    })


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            form.save()
            messages.success(request, "Categoria atualizada com sucesso!")
            return redirect("categories:list")
    else:
        form = CategoryForm(instance=category)

    return render(request, "categories/category_form.html", {
        "form": form,
        "title": "Editar categoria",
    })


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        category.delete()
        messages.success(request, "Categoria excluída com sucesso!")
        return redirect("categories:list")

    return render(request, "categories/category_confirm_delete.html", {
        "category": category,
    })
