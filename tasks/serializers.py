from rest_framework import serializers
from .models import Category, Task
from django.utils import timezone

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "created_at"]
        read_only_fields = ["created_at"]

    def validate_name(self, value):
        user = self.context["request"].user
        qs = Category.objects.filter(user=user, name=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Category already exists")
        return value

class TaskSerializer(serializers.ModelSerializer):
    is_overdue = serializers.SerializerMethodField()
    class Meta:
        model = Task
        fields = ["id", "title", "description", "category", "status", "priority", "deadline", "is_overdue", "created_at", "updated_at", "completed_at"]
        read_only_fields = ["created_at", "updated_at", "completed_at"]

    def get_is_overdue(self, obj) -> bool:
        if obj.deadline is not None and obj.deadline < timezone.localdate() and obj.status != obj.Status.DONE:
            return True
        return False

    def validate_deadline(self, value):
        if value is None:
            return value
        if value < timezone.localdate():
            raise serializers.ValidationError("Deadline cannot be in the past.")
        return value

    def validate_category(self, value):
        if value is None:
            return value
        if value.user != self.context["request"].user:
            raise serializers.ValidationError("the category does not exist or is not yours")
        return value

class TaskSummarySerializer(serializers.Serializer):
    total = serializers.IntegerField()
    todo = serializers.IntegerField()
    in_progress = serializers.IntegerField()
    done = serializers.IntegerField()
    overdue = serializers.IntegerField()
    completion_rate = serializers.FloatField()

class DailyItemSerializer(serializers.Serializer):
    date = serializers.DateField()
    completed = serializers.IntegerField()

class DailySummarySerializer(serializers.Serializer):
    days = serializers.IntegerField()
    total_completed = serializers.IntegerField()
    results = DailyItemSerializer(many=True)



