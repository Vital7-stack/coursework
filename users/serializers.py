from rest_framework import serializers

from users.models import User


class RegisterSerializer(serializers.ModelSerializer):
    """Сериализатор регистрации: email, пароль, telegram_chat_id."""

    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('id', 'email', 'password', 'telegram_chat_id')

    def create(self, validated_data):
        # create_user хеширует пароль (просто create сохранил бы открытый текст!)
        return User.objects.create_user(**validated_data)
