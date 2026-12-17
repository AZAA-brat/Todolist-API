from django.db.models import Q, Count
from django.db.models.functions import TruncDate
from django.utils import timezone
from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import CategorySerializer, TaskSerializer, TaskSummarySerializer, DailyItemSerializer, DailySummarySerializer
from .models import Category, Task
from .filters import TaskFilter
from drf_spectacular.utils import extend_schema_view, extend_schema, OpenApiParameter, OpenApiResponse
from datetime import timedelta

@extend_schema_view(
    get=extend_schema(summary="Get categories by filtering", tags=["Category"]),
    post=extend_schema(summary="Create new category", tags=["Category"])
)
class CategoriesList(ListCreateAPIView):
    serializer_class = CategorySerializer
    queryset = Category.objects.none().order_by("-created_at")

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



@extend_schema_view(
    get=extend_schema(summary="Get category by id", tags=["Categories"]),
    put=extend_schema(summary="Completely replace category by id", tags=["Categories"]),
    patch=extend_schema(summary="Update category by id", tags=["Categories"]),
    delete=extend_schema(summary="Delete category by id", tags=["Categories"])
)
class CategoriesDetail(RetrieveUpdateDestroyAPIView):
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user).order_by("-created_at")



@extend_schema_view(
    get=extend_schema(summary="Get tasks by filtering", tags=["Task"]),
    post=extend_schema(summary="Create new Task", tags=["Task"])
)
class TasksList(ListCreateAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.none().order_by("-created_at")
    filterset_class = TaskFilter
    search_fields = ["title", "description"]
    ordering_fields = ["deadline", "priority", "created_at"]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



@extend_schema_view(
    get=extend_schema(summary="Get task by id", tags=["Tasks"]),
    put=extend_schema(summary="Completely replace task by id", tags=["Tasks"]),
    patch=extend_schema(summary="Update task by id", tags=["Tasks"]),
    delete=extend_schema(summary="Delete task by id", tags=["Tasks"])
)
class TasksDetail(RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by("-created_at")



@extend_schema_view(
    get=extend_schema(summary="Get your tasks summary", tags=["Stats"])
)
class TaskSummary(APIView):
    @extend_schema(responses=TaskSummarySerializer)
    def get(self, request):
        tasks = Task.objects.filter(user=request.user)
        overdue = Q(deadline__lt=timezone.localdate()) & ~Q(status=Task.Status.DONE)

        data = tasks.aggregate(
            total=Count("id"),
            todo=Count("id", filter=Q(status=Task.Status.TODO)),
            in_progress=Count("id", filter=Q(status=Task.Status.IN_PROGRESS)),
            overdue=Count("id", filter=overdue),
            done=Count("id", filter=Q(status=Task.Status.DONE))
        )
        if data["total"] == 0:
            data["completion_rate"] = 0
        else:
            data["completion_rate"] = round(data["done"] / data["total"] * 100, 1)

        return Response(data)



@extend_schema_view(
    get=extend_schema(summary="Get your daily summary", tags=["Stats"])
)
class TaskDaily(APIView):
    @extend_schema(
        responses={200: DailySummarySerializer, 400: OpenApiResponse(description="Invalid 'days' parameter")},
        parameters=[OpenApiParameter("days", int, required=False, description="Number of days to include in the summary")]
    )
    def get(self, request):
        try:
            days = int(request.query_params.get("days", 7))
        except ValueError:
            return Response({"detail": "days must be a number"}, status=status.HTTP_400_BAD_REQUEST)
        if not 1 <= days <= 30:
            return Response({"detail": "days must be 1-30"}, status=status.HTTP_400_BAD_REQUEST)

        today = timezone.localdate()
        start = today - timedelta(days=days - 1)

        rows = (
            Task.objects.filter(user=request.user, completed_at__date__gte=start)
            .annotate(day=TruncDate("completed_at"))
            .values("day")
            .annotate(count=Count("id"))
        )
        counts = {row["day"]: row["count"] for row in rows}

        results = []
        for i in range(days):
            d = start + timedelta(days=i)
            results.append({"date": d, "completed": counts.get(d, 0)})

        return Response({
            "days": days,
            "total_completed": sum(r["completed"] for r in results),
            "results": results,
        })