from django.contrib import admin
from .models import Post,Category,AboutUs



#the below class is used to customize the admin panel , generally th eadmin panel has the post and category tables which we cretaed . 
# In that post we can directly changes the content and it display with all the values such as title,contnt,imgaage url.
# if u want to change or display the relevent fileds that time we can use this clss to display the relevent clsss
# so the below class display title and content 
class PostAdmin(admin.ModelAdmin):
    list_display=('title','content','img_url','category')
    search_fields =('title','content') # used to search the post and content 
    list_filter=('category','created_at')

# Register your models here.
admin.site.register(Post,PostAdmin)
admin.site.register(Category)
admin.site.register(AboutUs)

