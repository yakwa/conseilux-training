from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app.courses import bp
from app.models import Course, Lesson, Enrollment, Quiz, QuizAttempt, QuizQuestion, QuizOption
from app import db
import json

@bp.route('/player/<int:course_id>')
@login_required
def player(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Check if user is enrolled
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.id,
        course_id=course_id
    ).first()
    
    if not enrollment:
        return redirect(url_for('main.course_detail', course_id=course_id))
    
    # Get the lesson to play (from query param or first lesson)
    lesson_id = request.args.get('lesson_id', type=int)
    
    if lesson_id:
        current_lesson = Lesson.query.get_or_404(lesson_id)
    else:
        # Get first lesson from first module
        if course.modules and course.modules[0].lessons:
            current_lesson = sorted(course.modules[0].lessons, key=lambda l: l.order)[0]
        else:
            current_lesson = None
    
    return render_template('courses/player.html', 
                         title='Course Player', 
                         course=course,
                         current_lesson=current_lesson)

@bp.route('/quiz/<int:quiz_id>', methods=['GET', 'POST'])
@login_required
def take_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    
    # Check if user is enrolled in the course
    course_id = quiz.lesson.module.course_id
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.id,
        course_id=course_id
    ).first()
    
    if not enrollment:
        flash('Vous devez être inscrit au cours pour passer ce quiz.', 'warning')
        return redirect(url_for('main.course_detail', course_id=course_id))
    
    if request.method == 'POST':
        # Process quiz submission
        answers = {}
        score = 0
        total_questions = len(quiz.questions)
        
        for question in quiz.questions:
            answer_key = f'question_{question.id}'
            user_answer = request.form.get(answer_key)
            
            if user_answer:
                answers[str(question.id)] = user_answer
                
                # Check if answer is correct
                correct_option = QuizOption.query.filter_by(
                    question_id=question.id,
                    is_correct=True
                ).first()
                
                if correct_option and str(correct_option.id) == user_answer:
                    score += 1
        
        # Calculate percentage
        percentage = (score / total_questions * 100) if total_questions > 0 else 0
        
        # Save attempt
        attempt = QuizAttempt(
            user_id=current_user.id,
            quiz_id=quiz_id,
            score=percentage,
            answers=json.dumps(answers)
        )
        db.session.add(attempt)
        db.session.commit()
        
        # Redirect to results
        return redirect(url_for('courses.quiz_result', attempt_id=attempt.id))
    
    # GET request - show quiz
    questions = QuizQuestion.query.filter_by(quiz_id=quiz_id).order_by(QuizQuestion.order).all()
    return render_template('courses/take_quiz.html', 
                         title=quiz.title,
                         quiz=quiz,
                         questions=questions)

@bp.route('/quiz/result/<int:attempt_id>')
@login_required
def quiz_result(attempt_id):
    attempt = QuizAttempt.query.get_or_404(attempt_id)
    
    # Verify this is the user's attempt
    if attempt.user_id != current_user.id:
        flash('Accès non autorisé.', 'danger')
        return redirect(url_for('main.index'))
    
    quiz = attempt.quiz
    passed = attempt.score >= quiz.passing_score
    
    return render_template('courses/quiz_result.html',
                         title='Résultat du Quiz',
                         attempt=attempt,
                         quiz=quiz,
                         passed=passed)
