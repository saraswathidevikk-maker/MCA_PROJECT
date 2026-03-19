from django.contrib import admin

# Register your models here.
# user_login ,dam_master ,category_settings ,pic_pool
# dam_pic_history ,staff_details ,feedback, staff_query


from .models import user_login, user_details

from.models import user_login,dam_master ,category_settings ,pic_pool
from.models import dam_pic_history ,staff_details ,feedback, staff_query


admin.site.register(user_login)
admin.site.register(user_details)
admin.site.register(dam_master)
admin.site.register(category_settings)
admin.site.register(pic_pool)
admin.site.register(dam_pic_history)
admin.site.register(staff_details)
admin.site.register(feedback)
admin.site.register(staff_query)
