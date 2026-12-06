from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import status, serializers
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response

from users.serializers import RegisterSerializer


@extend_schema(
    summary='Регистрация пользователя',
    description='Создаёт пользователя по email и паролю. '
                'Поле telegram_chat_id необязательно — заполняется позже.',
    tags=['Авторизация'],
)
class RegisterAPIView(APIView):
    """POST /api/users/register/ — регистрация нового пользователя."""

    permission_classes = [AllowAny]  # регистрироваться можно без токена

    @extend_schema(
        request=RegisterSerializer,
        responses={
            status.HTTP_201_CREATED: RegisterSerializer,
            status.HTTP_400_BAD_REQUEST: inline_serializer(
                name='RegisterErrorResponse',
                fields={'email': serializers.CharField()},
            ),
        },
    )
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
