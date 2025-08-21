from django.contrib import admin
from emotion.models import CustomUser,ContactUs,Feedback, Playlist, PlaylistSong, Recommendation, UploadedImage

admin.site.register(CustomUser)

admin.site.register(ContactUs)
# @admin.register(ContactUs)
# class ContactUsAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'subject', 'created_at')
#     readonly_fields = ('name', 'email', 'phone', 'subject', 'message', 'created_at', 'updated_at')
#     search_fields = ('name', 'email', 'subject')
#     ordering = ('-created_at',)


admin.site.register(Feedback)    
admin.site.register(Playlist)
admin.site.register(PlaylistSong)
admin.site.register(Recommendation) 
admin.site.register(UploadedImage)
