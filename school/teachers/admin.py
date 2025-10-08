from django.contrib import admin
from .models import Teacher

# Register your models here.
class TeacherModelAdmin(admin.ModelAdmin):
    list_display=['name','subject','contact','email','image']
    search_fields=['name','subject','contact','email','image']

admin.site.register(Teacher,TeacherModelAdmin)