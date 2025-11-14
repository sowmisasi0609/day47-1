from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import BlogViewSet, CommentCreateView

router = DefaultRouter()
router.register(r'blogs', BlogViewSet)

urlpatterns = [
    path('blogs/<int:blog_id>/comments/', CommentCreateView.as_view()),
]

urlpatterns += router.urls

