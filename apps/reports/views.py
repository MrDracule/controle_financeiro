
import csv
from io import BytesIO

from django.shortcuts import render
from django.http import HttpResponse

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from .services import get_report_data


def get_filtered_report(request):
    return get_report_data(
        start_date=request.GET.get("start_date", ""),
        end_date=request.GET.get("end_date", ""),
        card_id=request.GET.get("card", ""),
        category_id=request.GET.get("category", ""),
        transaction_type=request.GET.get("type", ""),
    )


def report_list(request):
    data = get_filtered_report(request)
    return render(request, "reports/report_list.html", data)


def report_export_csv(request):
    data = get_filtered_report(request)

    if data["filter_errors"]:
        return HttpResponse(
            "Não foi possível exportar: verifique os filtros informados.",
            status=400,
        )

    response = HttpResponse(
        content_type="text/csv; charset=utf-8-sig"
    )

    response["Content-Disposition"] = (
        'attachment; filename="relatorio_financeiro.csv"'
    )

    writer = csv.writer(response, delimiter=";")

    writer.writerow([
        "Descrição",
        "Cartão",
        "Categoria",
        "Tipo",
        "Data",
        "Valor",
    ])

    for transaction in data["transactions"]:
        tipo = (
            "Despesa"
            if transaction.transaction_type == "expense"
            else "Receita"
        )

        writer.writerow([
            transaction.description,
            transaction.card.name,
            transaction.category.name,
            tipo,
            transaction.date.strftime("%d/%m/%Y"),
            str(transaction.amount).replace(".", ","),
        ])

    return response


def report_export_pdf(request):
    data = get_filtered_report(request)

    if data["filter_errors"]:
        return HttpResponse(
            "Não foi possível exportar: verifique os filtros informados.",
            status=400,
        )

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    styles = getSampleStyleSheet()
    elements = []

    # Cabeçalho
    elements.append(
        Paragraph("Finance Control", styles["Title"])
    )

    elements.append(
        Paragraph("Relatório Financeiro", styles["Heading2"])
    )

    elements.append(Spacer(1, 0.5 * cm))

    # Período
    periodo = "Todo o histórico"

    if data["start_date"] or data["end_date"]:
        periodo = (
            f"{data['start_date'] or 'Início'} até "
            f"{data['end_date'] or 'Hoje'}"
        )

    elements.append(
        Paragraph(f"Período: {periodo}", styles["Normal"])
    )

    elements.append(Spacer(1, 0.5 * cm))

    # Indicadores
    resumo = [
        ["Despesas", "Receitas", "Saldo", "Transações"],
        [
            f"R$ {data['total_expenses']:.2f}",
            f"R$ {data['total_income']:.2f}",
            f"R$ {data['balance']:.2f}",
            str(data["total_transactions"]),
        ],
    ]

    resumo_table = Table(
        resumo,
        colWidths=[6 * cm, 6 * cm, 6 * cm, 6 * cm],
    )

    resumo_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#343a40")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#f1f3f5")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    elements.append(resumo_table)
    elements.append(Spacer(1, 0.7 * cm))

    # Tabela de transações
    elements.append(
        Paragraph("Movimentações financeiras", styles["Heading2"])
    )

    tabela = [[
        "Descrição",
        "Cartão",
        "Categoria",
        "Tipo",
        "Data",
        "Valor",
    ]]

    for transaction in data["transactions"]:
        tipo = (
            "Despesa"
            if transaction.transaction_type == "expense"
            else "Receita"
        )

        tabela.append([
            transaction.description,
            transaction.card.name,
            transaction.category.name,
            tipo,
            transaction.date.strftime("%d/%m/%Y"),
            f"R$ {transaction.amount:.2f}",
        ])

    tabela_pdf = Table(
        tabela,
        repeatRows=1,
        colWidths=[
            7 * cm,
            4 * cm,
            4 * cm,
            3 * cm,
            3 * cm,
            3 * cm,
        ],
    )

    tabela_pdf.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#343a40")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#f1f3f5"),
        ]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))

    elements.append(tabela_pdf)

    document.build(elements)

    pdf = buffer.getvalue()
    buffer.close()

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        'attachment; filename="relatorio_financeiro.pdf"'
    )

    return response