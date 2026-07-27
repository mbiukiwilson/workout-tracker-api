from extensions import db
from sqlalchemy.orm import validates


# =====================================
# Workout Model
# =====================================

class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False, unique=True)
    date = db.Column(db.String(20), nullable=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    @validates("title")
    def validate_title(self, key, value):
        if not value or len(value.strip()) < 3:
            raise ValueError("Workout title must be at least 3 characters.")
        return value.strip()

    @validates("date")
    def validate_date(self, key, value):
        if not value or not value.strip():
            raise ValueError("Date is required.")
        return value.strip()

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "date": self.date,
            "exercises": [
                {
                    "id": we.id,
                    "exercise_id": we.exercise.id,
                    "exercise": we.exercise.name,
                    "muscle_group": we.exercise.muscle_group,
                    "sets": we.sets,
                    "reps": we.reps,
                    "duration": we.duration
                }
                for we in self.workout_exercises
            ]
        }


# =====================================
# Exercise Model
# =====================================

class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    muscle_group = db.Column(db.String(100), nullable=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or len(value.strip()) < 2:
            raise ValueError("Exercise name must contain at least 2 characters.")
        return value.strip()

    @validates("muscle_group")
    def validate_muscle_group(self, key, value):
        if not value or not value.strip():
            raise ValueError("Muscle group is required.")
        return value.strip()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "muscle_group": self.muscle_group
        }


# =====================================
# WorkoutExercise Model
# =====================================

class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    sets = db.Column(db.Integer, nullable=False)
    reps = db.Column(db.Integer, nullable=True)
    duration = db.Column(db.Integer, nullable=True)

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    @validates("sets")
    def validate_sets(self, key, value):
        if value is None or value <= 0:
            raise ValueError("Sets must be greater than zero.")
        return value

    @validates("reps")
    def validate_reps(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Reps cannot be negative.")
        return value

    @validates("duration")
    def validate_duration(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Duration cannot be negative.")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "workout_id": self.workout_id,
            "exercise_id": self.exercise_id,
            "exercise": self.exercise.name if self.exercise else None,
            "muscle_group": self.exercise.muscle_group if self.exercise else None,
            "sets": self.sets,
            "reps": self.reps,
            "duration": self.duration
        }