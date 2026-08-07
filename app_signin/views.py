from django.shortcuts import render, redirect
from .forms import ModelUserForm
from django.views import View




def main_page(request):
    return render(
        request=request,
        template_name="main_page.html"
    )


class sign_in(View):
    def get(self, request):
        form = ModelUserForm(data=None)
        return render(
            request=request,
            template_name="registrations/registration_page.html",
            context={"form":form}
        )

    def post(self, request):
        form = ModelUserForm(data=request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.set_password(form.cleaned_data["password"])
            data.save()
            return redirect(to="main_page")

        return render(
                    request=request,
                    template_name="registrations/registration_page.html",
                    context={"form":form}
                )
        