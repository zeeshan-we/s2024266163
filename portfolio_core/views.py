from django.shortcuts import render

from portfolio_core.context import get_portfolio_context


def index(request):
    return render(request, "index.html", get_portfolio_context())
