from django.contrib.auth.models import User
from django.shortcuts import render
from django.utils import timezone
from rest_framework import generics, permissions, viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import (
 api_view,
 authentication_classes,
 permission_classes,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .forms import BookingForm
from .models import Booking, Menu
from .serializers import BookingSerializer, MenuSerializer, UserSerializer

# Create your views here.


def index(request):
 return render(request, 'index.html', {})

class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()

    serializer_class = UserSerializer

    permission_classes = (permissions.IsAuthenticated,)

class MenuItemsView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (TokenAuthentication,)
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    
class BookingViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def msg(request):
    return Response({"message": "This view is protected"})

def about(request):
    return render(request, 'about.html')


def menu(request):
    menu_items = Menu.objects.all()

    return render(
        request,
        'menu.html',
        {'menu_items': menu_items}
    )

def book(request):
    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            booking_date = form.cleaned_data["booking_date"]

            if timezone.is_naive(booking_date):
                booking_date = timezone.make_aware(booking_date)

            Booking.objects.create(
                Name=form.cleaned_data["name"],
                No_of_guests=form.cleaned_data["number_of_guests"],
                BookingDate=booking_date,
            )

            return render(
                request,
                "booking_success.html",
                {"name": form.cleaned_data["name"]},
            )

    else:
        form = BookingForm()

    return render(request, "book.html", {"form": form})