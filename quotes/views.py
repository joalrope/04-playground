"""
This module provides a function to return the quotes index.
"""

# from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

# Create your views here.


# Returns:
#     HttpResponse: _description_
def days_week(request: HttpRequest, day: str) -> HttpResponse:
    """Return HttpResponse for the quotes days."""
    _ = request

    day_quote = {
        "monday": "I think, therefore I am.",
        "tuesday": "The only thing we have to fear is fear itself.",
        "wednesday": "Never say never.",
        "thursday": "The only way to do great work is to love what you do.",
        "friday": "In the middle of difficulty lies opportunity.",
        "saturday": "You miss 100% of the shots you don't take.",
        "sunday": "Life is 10% what happens to you and 90% how you react to it.",
    }

    if day not in day_quote:
        return HttpResponse(f"{day} is not a valid day.")

    quote = day_quote.get(day)

    if not quote:
        return HttpResponse("There is no quote for this day!!!!.")
    return HttpResponse(f"Hello {day}, the quote for this day is: {quote}.")


def index(request: HttpRequest) -> HttpResponse:
    """Return HttpResponse for the quotes index."""
    # request is required by Django but not used directly
    _ = request
    return HttpResponse("Hello, world. You're at the quotes index.")

    # return render(request, 'index.html')


def monday(request: HttpRequest) -> HttpResponse:
    """Return HttpResponse for the quotes monday."""
    _ = request
    return HttpResponse("Hello monday.")


def tuesday(request: HttpRequest) -> HttpResponse:
    """Return HttpResponse for the quotes tuesday."""
    _ = request
    return HttpResponse("Hello tuesday.")
