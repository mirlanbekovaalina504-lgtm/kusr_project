from django.contrib import admin
from .models import Post, Category # from django.contrib import admin
from .models import Post, Category, Tag, Comment

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'pub_date')
    filter_horizontal = ('tags',)

admin.site.register(Post, PostAdmin)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Comment)
