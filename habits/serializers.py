from rest_framework import serializers

from habits.models import Habit

MAX_EXECUTION_TIME = 120          # секунд
MAX_PERIODICITY = 7               # дней


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = (
            'id', 'user', 'place', 'time', 'action',
            'is_pleasant', 'related_habit', 'periodicity',
            'reward', 'execution_time', 'is_public',
        )
        read_only_fields = ('user',)

    def validate(self, attrs):
        # При PATCH берём значения из существующей записи, если поле не передано
        instance = getattr(self, 'instance', None)
        reward = attrs.get('reward', getattr(instance, 'reward', None))
        related = attrs.get('related_habit', getattr(instance, 'related_habit', None))
        is_pleasant = attrs.get('is_pleasant', getattr(instance, 'is_pleasant', False))
        execution_time = attrs.get('execution_time', getattr(instance, 'execution_time', None))
        periodicity = attrs.get('periodicity', getattr(instance, 'periodicity', 1))

        # Правило 1: вознаграждение и связанная привычка — взаимоисключающие
        if reward and related:
            raise serializers.ValidationError(
                'Нельзя указать одновременно вознаграждение и связанную привычку.'
            )

        # Правило 2: на выполнение не больше 120 секунд
        if execution_time and execution_time > MAX_EXECUTION_TIME:
            raise serializers.ValidationError(
                f'Время выполнения не может превышать {MAX_EXECUTION_TIME} секунд.'
            )

        # Правило 3: в связанные — только приятные привычки
        if related and not related.is_pleasant:
            raise serializers.ValidationError(
                'В связанные привычки можно указывать только приятные привычки.'
            )

        # Правило 4: у приятной не может быть ни вознаграждения, ни связанной
        if is_pleasant and (reward or related):
            raise serializers.ValidationError(
                'У приятной привычки не может быть вознаграждения или связанной привычки.'
            )

        # Правило 5: не реже 1 раза в 7 дней
        if periodicity > MAX_PERIODICITY or periodicity < 1:
            raise serializers.ValidationError(
                f'Периодичность — от 1 до {MAX_PERIODICITY} дней.'
            )

        return attrs
