from django.shortcuts import render, get_object_or_404
from ..models import Prediction

# pk is the number from the address: /result/3/ gives pk = 3
def result_view(request, pk):
    
    prediction = get_object_or_404(Prediction, pk=pk)

    recent_predictions = Prediction.objects.order_by("-created_at")[:10]

    return render(
        request,
        "object_detection/result.html",
        {
            "prediction": prediction,
            "recent_predictions": recent_predictions,
        }
    )