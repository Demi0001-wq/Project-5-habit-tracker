from django.core.exceptions import ValidationError

class HabitValidator:
    def __call__(self, value):
        reward = value.get('reward')
        associated_habit = value.get('associated_habit')
        time_to_complete = value.get('time_to_complete')
        is_pleasant = value.get('is_pleasant')
        periodicity = value.get('periodicity')

        # 1. Eliminate the simultaneous selection of a linked habit and indication of a reward.
        if reward and associated_habit:
            raise ValidationError("You cannot specify both a reward and an associated habit.")

        # 2. The execution time should be no more than 120 seconds.
        if time_to_complete and time_to_complete > 120:
            raise ValidationError("Execution time should not exceed 120 seconds.")

        # 3. Only habits with the pleasant habit attribute can be included in linked habits.
        if associated_habit and not associated_habit.is_pleasant:
            raise ValidationError("Associated habit must be a pleasant habit.")

        # 4. A pleasant habit cannot have a reward or an associated habit.
        if is_pleasant:
            if reward or associated_habit:
                raise ValidationError("A pleasant habit cannot have a reward or an associated habit.")

        # 5. Periodicity must be at least once every 7 days.
        if periodicity and periodicity > 7:
            raise ValidationError("Habit cannot be performed less than once every 7 days.")
