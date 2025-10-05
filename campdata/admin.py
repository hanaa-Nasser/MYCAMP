from django.contrib import admin

from .models import User, Housing, Family, Individual

admin.site.register(User)
admin.site.register(Housing)
admin.site.register(Family)
admin.site.register(Individual)
