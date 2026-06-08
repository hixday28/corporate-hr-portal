from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers, viewsets

from development.models import DevelopmentPlan, DevelopmentTask, Skill
from employees.models import Employee
from kedo.models import LeaveRequest
from news.models import News


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ["id", "full_name", "position", "department", "email", "phone", "hire_date", "manager"]


class NewsSerializer(serializers.ModelSerializer):
    author_name = serializers.SerializerMethodField()

    @extend_schema_field(serializers.CharField)
    def get_author_name(self, obj):
        return obj.author.get_full_name() or obj.author.username if obj.author else "Система"

    class Meta:
        model = News
        fields = ["id", "title", "text", "published_at", "author_name", "category"]


class LeaveRequestSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.full_name", read_only=True)
    request_number = serializers.CharField(read_only=True)

    class Meta:
        model = LeaveRequest
        fields = [
            "id",
            "request_number",
            "employee",
            "employee_name",
            "start_date",
            "end_date",
            "vacation_type",
            "comment",
            "status",
            "created_at",
            "updated_at",
        ]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name"]


class DevelopmentTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = DevelopmentTask
        fields = ["id", "plan", "title", "description", "status"]


class DevelopmentPlanSerializer(serializers.ModelSerializer):
    skills = serializers.SerializerMethodField()
    tasks = serializers.SerializerMethodField()

    class Meta:
        model = DevelopmentPlan
        fields = ["id", "employee", "goal", "description", "deadline", "status", "manager_comment", "skills", "tasks"]

    @extend_schema_field(SkillSerializer(many=True))
    def get_skills(self, obj):
        return SkillSerializer(obj.skills.filter(is_deleted=False), many=True).data

    @extend_schema_field(DevelopmentTaskSerializer(many=True))
    def get_tasks(self, obj):
        return DevelopmentTaskSerializer(obj.tasks.filter(is_deleted=False), many=True).data


class EmployeeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Employee.objects.filter(is_deleted=False).select_related("manager", "user")
    serializer_class = EmployeeSerializer


class NewsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = News.objects.filter(is_deleted=False).select_related("author")
    serializer_class = NewsSerializer


class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.filter(is_deleted=False, employee__is_deleted=False).select_related("employee")
    serializer_class = LeaveRequestSerializer


class DevelopmentPlanViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DevelopmentPlan.objects.filter(
        is_deleted=False,
        employee__is_deleted=False,
    ).select_related("employee").prefetch_related("skills", "tasks")
    serializer_class = DevelopmentPlanSerializer
