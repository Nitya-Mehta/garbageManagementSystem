from django.contrib import admin
from .models import area_master,complaints,feedbacks_master_byUsers,feedbacks_master_byGC

class AreaMasterAdmin(admin.ModelAdmin):
    list_display = ('area_id', 'area_name', 'status_id')
    search_fields = ('area_name',)
    list_filter = ('status_id',)

class ComplaintsMasterAdmin(admin.ModelAdmin):
    list_display = ('complaint_id', 'complainant_name', 'complainant_contact_no', 'complainant_email', 'area', 'status')
    search_fields = ('complainant_email', 'complainant_name', 'complainant_contact_no', 'complainant_address', 'detailed_description')
    list_filter = ('status', 'area')
    ordering = ('-complaint_id',)

class FeedbacksUsersAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title', 'description')

class FeedbacksGCAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title', 'description')

admin.site.register(area_master, AreaMasterAdmin)
admin.site.register(complaints, ComplaintsMasterAdmin)
admin.site.register(feedbacks_master_byUsers, FeedbacksUsersAdmin)
admin.site.register(feedbacks_master_byGC, FeedbacksGCAdmin)
