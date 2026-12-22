from django import forms
from django.core import signing

from .models import ContactMessage

STAMP_SALT = "contact-form-opened"
MIN_SECONDS = 2


class ContactForm(forms.ModelForm):
    # People never see "website"; form-filling bots complete it.
    website = forms.CharField(required=False, label="Leave this field empty")
    opened = forms.CharField(widget=forms.HiddenInput, required=False)

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "message": forms.Textarea(attrs={"rows": 6}),
        }
        error_messages = {
            "name": {"required": "Enter your name."},
            "email": {"required": "Enter your email address so Purva can reply.",
                      "invalid": "Check the email address. It should look like name@example.com."},
            "message": {"required": "Write a short message."},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.is_bound:
            self.fields["opened"].initial = signing.dumps(1, salt=STAMP_SALT)
        for name in self.errors if self.is_bound else []:
            if name in self.fields:
                self.fields[name].widget.attrs.update({"aria-invalid": "true", "aria-describedby": f"{name}-error"})

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Add a little more detail, at least 10 characters.")
        return message

    @property
    def looks_automated(self):
        if self.cleaned_data.get("website"):
            return True
        stamp = self.cleaned_data.get("opened", "")
        try:
            signing.loads(stamp, salt=STAMP_SALT, max_age=60 * 60 * 24)
        except signing.BadSignature:  # also covers expired stamps
            return True
        try:
            signing.loads(stamp, salt=STAMP_SALT, max_age=MIN_SECONDS)
            return True  # submitted faster than a person can type
        except signing.SignatureExpired:
            return False
