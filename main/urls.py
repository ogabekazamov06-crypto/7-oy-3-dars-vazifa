from django.urls import path

from .views import home, news_detail, news_by_category, add_news, add_category, update_news, delete_news, save_comment, \
    update_comment, delete_comment

urlpatterns = [
    path('', home, name='home'),
    path('new/<int:news_id>/', news_detail, name='detail'),
    path('new/<int:news_id>/update', update_news, name='update'),
    path('new/<int:news_id>/delete', delete_news, name='delete'),
    path('news/add/', add_news, name='add_news'),

    path('news/<int:news_id>/comment/add/', save_comment, name='save_comment'),
    path('news/<int:news_id>/comment/<int:comment _id>/', update_comment, name='update_comment'),
    path('news/comment/<int:comment_id>/delete/', delete_comment, name='delete_comment'),

    path('category/add/', add_category, name='add_category'),
    path('categories/<int:category_id>/', news_by_category, name='news_by_category'),

]