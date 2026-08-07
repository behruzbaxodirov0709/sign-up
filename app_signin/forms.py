from django import forms
from .models import ModelUser

class ModelUserForm(forms.ModelForm):
    confirmation_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class":"form-control",
                "placeholder":"Parolni qayta kiriting..."
            }
        )
    )
    class Meta:
        model = ModelUser
        fields = ["username", "first_name", "last_name", "email", "address", "phone_number", "password"]
        widgets = {
            "password":forms.PasswordInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Parolni kiriting..."
                }
            )
        }


    def clean(self):
        data = super().clean()
        username = data.get("username")
        password = data.get("password")
        confirmation_password = data.get("confirmation_password")
        

        if len(username) < 6:
            raise forms.ValidationError("Username kamida 6ta belgidan iborat bo'lishi kerak !")

        if username[0].isdigit():
            raise forms.ValidationError("Username raqam bilan boshlanmasligi zarur !")

        elements = []
        for element in username:
            if element.isdigit():
                elements.append(element)
        if len(elements) > 4:
            raise forms.ValidationError("Usernameda ko'pi bilan 4 ta raqam qatnashishi mumkin !")
        if len(elements) < 1:
            raise forms.ValidationError("Usernameda kamida 1 ta raqam bo'lsin !")

        if password and confirmation_password and password != confirmation_password:
            raise forms.ValidationError("Parollar mos emas !")


        return data




    def clean_password(self):
        data = super().clean()
        password = data.get("password")

        if len(password) < 8:
            raise forms.ValidationError("Parol kamida 8 ta belgidan iborat bo'lishi kerak !")
        
                             
        if password[0].isdigit():
            raise forms.ValidationError("Parol raqam bilan boshlanmasligi zarur")

        elements = []
        for element in password:
            if element.isalpha():
                elements.append(element)
        if len(elements) > 4:
            raise forms.ValidationError("Parolda ko'pi bilan 4 ta harf qatnashishi mumkin !")
        if len(elements) < 1:
            raise forms.ValidationError("Parolda kamida 1 ta harf bo'lsin !")

        return password