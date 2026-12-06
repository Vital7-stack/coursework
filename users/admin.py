from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import User


@admin.register(User)
class MyUserAdmin(UserAdmin):
    list_display = ('id', 'email', 'telegram_chat_id')
    search_fields = ('email',)
    ordering = ('email',)

    # Стандартный UserAdmin ссылается на поле username, которого нет.
    # Поэтому задаём наборы полей заново:
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')}),
        ('Разрешения', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Важные даты', {'fields': ('last_login', 'date_joined')}),
        ('Telegram', {'fields': ('telegram_chat_id',)}),
    )

    # То же для страницы «Добавить пользователя»
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2'),
        }),
    )
