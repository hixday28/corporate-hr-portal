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
    author_name = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = News
        fields = ["id", "title", "text", "published_at", "author_name", "category"]


class LeaveRequestSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.full_name", read_only=True)

    class Meta:
        model = LeaveRequest
        fields = ["id", "employee", "employee_name", "start_date", "end_date", "vacation_type", "comment", "status"]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name"]


class DevelopmentTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = DevelopmentTask
        fields = ["id", "plan", "title", "description", "status"]


class DevelopmentPlanSerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)
    tasks = DevelopmentTaskSerializer(many=True, read_only=True)

    class Meta:
        model = DevelopmentPlan
        fields = ["id", "employee", "goal", "description", "deadline", "status", "manager_comment", "skills", "tasks"]


class EmployeeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Employee.objects.select_related("manager", "user")
    serializer_class = EmployeeSerializer


class NewsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = News.objects.select_related("author")
    serializer_class = NewsSerializer


class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.select_related("employee")
    serializer_class = LeaveRequestSerializer


class DevelopmentPlanViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DevelopmentPlan.objects.select_related("employee").prefetch_related("skills", "tasks")
    serializer_class = DevelopmentPlanSerializer
