from django import forms


class BookingForm(forms.Form):
    name = forms.CharField(
        max_length=255,
        label="Your Name",
    )

    number_of_guests = forms.IntegerField(
        min_value=1,
        label="Number of Guests",
    )

    booking_date = forms.DateTimeField(
        label="Booking Date and Time",
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M",
        ),
    )