from flask import request, jsonify

from app import app
from extensions import db
from models import Workout, Exercise, WorkoutExercise


# ======================================
# HOME
# ======================================

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Workout Tracker API is running!"
    })


# ======================================
# WORKOUT ROUTES
# ======================================

@app.route("/workouts", methods=["GET"])
def get_workouts():

    workouts = Workout.query.all()

    return jsonify([workout.to_dict() for workout in workouts])


@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):

    workout = Workout.query.get(id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    return jsonify(workout.to_dict())


@app.route("/workouts", methods=["POST"])
def create_workout():

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    try:

        workout = Workout(
            title=data["title"],
            date=data["date"]
        )

        db.session.add(workout)
        db.session.commit()

        return jsonify(workout.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):

    workout = Workout.query.get(id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({
        "message": "Workout deleted successfully"
    }), 200


# ======================================
# EXERCISE ROUTES
# ======================================

@app.route("/exercises", methods=["GET"])
def get_exercises():

    exercises = Exercise.query.all()

    return jsonify([exercise.to_dict() for exercise in exercises])


@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):

    exercise = Exercise.query.get(id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    return jsonify(exercise.to_dict())


@app.route("/exercises", methods=["POST"])
def create_exercise():

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    try:

        exercise = Exercise(
            name=data["name"],
            muscle_group=data["muscle_group"]
        )

        db.session.add(exercise)
        db.session.commit()

        return jsonify(exercise.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):

    exercise = Exercise.query.get(id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({
        "message": "Exercise deleted successfully"
    }), 200


# ======================================
# ADD EXERCISE TO WORKOUT
# ======================================

@app.route("/workouts/<int:workout_id>/exercises", methods=["POST"])
def add_exercise_to_workout(workout_id):

    workout = Workout.query.get(workout_id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    data = request.get_json()

    exercise = Exercise.query.get(data["exercise_id"])

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    workout_exercise = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        sets=data["sets"],
        reps=data.get("reps"),
        duration=data.get("duration")
    )

    db.session.add(workout_exercise)
    db.session.commit()

    return jsonify(workout_exercise.to_dict()), 201


# ======================================
# GET EXERCISES FOR A WORKOUT
# ======================================

@app.route("/workouts/<int:workout_id>/exercises", methods=["GET"])
def get_workout_exercises(workout_id):

    workout = Workout.query.get(workout_id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    exercises = []

    for item in workout.workout_exercises:

        exercises.append({
            "id": item.id,
            "exercise": item.exercise.name,
            "muscle_group": item.exercise.muscle_group,
            "sets": item.sets,
            "reps": item.reps,
            "duration": item.duration
        })

    return jsonify(exercises)