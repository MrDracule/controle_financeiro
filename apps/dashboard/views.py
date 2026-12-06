
from django.shortcuts import render

from .services import get_dashboard_data


def dashboard(request):
    selected_card_id = request.GET.get("card")
    period = request.GET.get("period", "all")
    start_date = request.GET.get("start_date", "")
    end_date = request.GET.get("end_date", "")

    try:
        selected_card_id = (
            int(selected_card_id) if selected_card_id else None
        )
    except (TypeError, ValueError):
        selected_card_id = None

    data = get_dashboard_data(
        selected_card_id=selected_card_id,
        period=period,
        start_date=start_date,
        end_date=end_date,
    )

    return render(request, "dashboard/dashboard.html", {
        **data,
        "selected_card_id": (
            data["selected_card"].id
            if data["selected_card"]
            else ""
        ),
    })
