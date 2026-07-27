from app import app
from extensions import db
from models import Workout, Exercise, WorkoutExercise

with app.app_context():

    # Clear old data
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # ----------------------
    # Workouts
    # ----------------------
    workout1 = Workout(
        title="Full Body Workout",
        date="2026-07-27"
    )

    workout2 = Workout(
        title="Leg Day",
        date="2026-07-28"
    )

    # ----------------------
    # Exercises
    # ----------------------
    exercise1 = Exercise(
        name="Push Ups",
        muscle_group="Chest"
    )

    exercise2 = Exercise(
        name="Squats",
        muscle_group="Legs"
    )

    exercise3 = Exercise(
        name="Plank",
        muscle_group="Core"
    )

    db.session.add_all([
        workout1,
        workout2,
        exercise1,
        exercise2,
        exercise3
    ])

    db.session.commit()

    # ----------------------
    # Workout Exercises
    # ----------------------
    we1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=exercise1.id,
        sets=3,
        reps=15
    )

    we2 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=exercise3.id,
        sets=2,
        duration=60
    )

    we3 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=exercise2.id,
        sets=4,
        reps=12
    )

    db.session.add_all([we1, we2, we3])

    db.session.commit()

    print("Database seeded successfully!")