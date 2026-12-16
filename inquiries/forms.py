from django import forms

from services.models import Service

from .models import ConsultationRequest, Inquiry


class SubmissionForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)
    service = forms.ModelChoiceField(
        queryset=Service.objects.none(), to_field_name="slug",
        empty_label="General enquiry", required=False,
    )

    class Meta:
        model = Inquiry
        fields = ("name", "email", "service", "message")
        labels = {"name": "Your name", "email": "Email address", "message": "Project brief"}
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "message": forms.Textarea(attrs={"rows": 5, "minlength": 10}),
        }
        help_texts = {
            "message": "10–750 characters. Leave out private records and documents.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = Service.objects.published()

    def clean(self):
        data = super().clean()
        if data.get("website") or (data.get("message") or "").lower().count("://") > 3:
            raise forms.ValidationError("Please remove links and try again.")
        return data


class ConsultationForm(SubmissionForm):
    class Meta(SubmissionForm.Meta):
        model = ConsultationRequest
        fields = (*SubmissionForm.Meta.fields, "preferred_date")
        widgets = {
            **SubmissionForm.Meta.widgets,
            "preferred_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }
        help_texts = {
            **SubmissionForm.Meta.help_texts,
            "preferred_date": "Bangladesh time. Dates are subject to confirmation.",
        }