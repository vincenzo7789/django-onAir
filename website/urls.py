from django.urls import path
from website.views import HomeView, TarifaView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("tarifa/", TarifaView.as_view(), name="tarifa"),
]