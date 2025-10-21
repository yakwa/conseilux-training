from flask import render_template, redirect, url_for, flash, request, abort, current_app
from flask_login import login_required, current_user
from app import db
from app.admin import bp
from app.admin.forms import (CourseForm, ModuleForm, LessonForm, 
                            CategoryForm, UserForm, DocumentForm, QuizForm, QuizQuestionForm)
from app.models import User, Course, Module, Lesson, Category, Enrollment, Document, Quiz, QuizQuestion, QuizOption
from app.utils import save_picture, delete_picture, save_video, delete_video, save_document, delete_document
from app.auth.forms import LoginForm
from flask_login import login_user

@bp.before_request
def require_admin():
    # Allow access to admin login page without being admin
    if request.endpoint == 'admin.admin_login':
        return
    if not current_user.is_authenticated or not current_user.is_admin:
        return redirect(url_for('admin.admin_login', next=request.url))

@bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    # If already logged-in admin, go to dashboard
    if current_user.is_authenticated and current_user.is_admin:
        return redirect(url_for('admin.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.is_admin and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next') or url_for('admin.dashboard')
            return redirect(next_page)
        else:
            flash("Accès refusé. Compte administrateur requis.", 'danger')
    return render_template('admin/login.html', title='Admin Login', form=form)

@bp.route('/')
@login_required
def dashboard():
    stats = {
        'total_users': User.query.count(),
        'total_courses': Course.query.count(),
        'total_enrollments': Enrollment.query.count(),
        'recent_users': User.query.order_by(User.created_at.desc()).limit(5).all()
    }
    return render_template('admin/dashboard.html', title='Admin Dashboard', stats=stats)

# User Management
@bp.route('/users')
@login_required
def users():
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', title='Manage Users', users=users)

@bp.route('/user/<int:user_id>', methods=['GET', 'POST'])
@login_required
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = UserForm()
    
    if form.validate_on_submit():
        user.username = form.username.data
        user.email = form.email.data
        user.is_admin = form.is_admin.data
        user.active = form.is_active.data
        db.session.commit()
        flash('User updated successfully!', 'success')
        return redirect(url_for('admin.users'))
    
    elif request.method == 'GET':
        form.username.data = user.username
        form.email.data = user.email
        form.is_admin.data = user.is_admin
        form.is_active.data = user.active
    
    return render_template('admin/user_form.html', title='Edit User', form=form, user=user)

# Course Management
@bp.route('/courses')
@login_required
def courses():
    courses = Course.query.order_by(Course.created_at.desc()).all()
    return render_template('admin/courses.html', title='Manage Courses', courses=courses)

@bp.route('/course/new', methods=['GET', 'POST'])
@login_required
def new_course():
    form = CourseForm()
    if form.validate_on_submit():
        course = Course(
            title=form.title.data,
            description=form.description.data,
            price=form.price.data,
            category_id=form.category.data,
            instructor_id=current_user.id,
            is_published=form.is_published.data
        )
        
        if form.image.data:
            picture_file = save_picture(form.image.data, 'course_images')
            course.image_url = picture_file
        
        db.session.add(course)
        db.session.commit()
        flash('Course created successfully!', 'success')
        return redirect(url_for('admin.courses'))
    
    return render_template('admin/course_form.html', 
                         title='New Course', 
                         form=form)

@bp.route('/course/<int:course_id>', methods=['GET', 'POST'])
@login_required
def edit_course(course_id):
    course = Course.query.get_or_404(course_id)
    form = CourseForm()
    
    if form.validate_on_submit():
        course.title = form.title.data
        course.description = form.description.data
        course.price = form.price.data
        course.category_id = form.category.data
        course.is_published = form.is_published.data
        
        if form.image.data:
            if course.image_url:
                delete_picture(course.image_url, 'course_images')
            picture_file = save_picture(form.image.data, 'course_images')
            course.image_url = picture_file
        
        db.session.commit()
        flash('Course updated successfully!', 'success')
        return redirect(url_for('admin.courses'))
    
    elif request.method == 'GET':
        form.title.data = course.title
        form.description.data = course.description
        form.price.data = course.price
        form.category.data = course.category_id
        form.is_published.data = course.is_published
    
    return render_template('admin/course_form.html', 
                         title='Edit Course', 
                         form=form, 
                         course=course)

@bp.route('/course/<int:course_id>/delete', methods=['POST'])
@login_required
def delete_course(course_id):
    course = Course.query.get_or_404(course_id)
    
    if course.image_url:
        delete_picture(course.image_url, 'course_images')
    
    db.session.delete(course)
    db.session.commit()
    flash('Course deleted successfully!', 'success')
    return redirect(url_for('admin.courses'))

# Module Management
@bp.route('/course/<int:course_id>/modules')
@login_required
def course_modules(course_id):
    course = Course.query.get_or_404(course_id)
    modules = Module.query.filter_by(course_id=course_id).order_by(Module.order).all()
    return render_template('admin/modules.html', title='Manage Modules', course=course, modules=modules)

@bp.route('/course/<int:course_id>/module/new', methods=['GET', 'POST'])
@login_required
def new_module(course_id):
    course = Course.query.get_or_404(course_id)
    form = ModuleForm()
    if form.validate_on_submit():
        module = Module(
            title=form.title.data,
            description=form.description.data,
            order=int(form.order.data),
            course_id=course_id
        )
        db.session.add(module)
        db.session.commit()
        flash('Module created successfully!', 'success')
        return redirect(url_for('admin.course_modules', course_id=course_id))
    
    return render_template('admin/module_form.html', title='New Module', form=form, course=course)

@bp.route('/module/<int:module_id>', methods=['GET', 'POST'])
@login_required
def edit_module(module_id):
    module = Module.query.get_or_404(module_id)
    form = ModuleForm()
    
    if form.validate_on_submit():
        module.title = form.title.data
        module.description = form.description.data
        module.order = int(form.order.data)
        db.session.commit()
        flash('Module updated successfully!', 'success')
        return redirect(url_for('admin.course_modules', course_id=module.course_id))
    
    elif request.method == 'GET':
        form.title.data = module.title
        form.description.data = module.description
        form.order.data = str(module.order)
    
    return render_template('admin/module_form.html', title='Edit Module', form=form, module=module, course=module.course)

@bp.route('/module/<int:module_id>/delete', methods=['POST'])
@login_required
def delete_module(module_id):
    module = Module.query.get_or_404(module_id)
    course_id = module.course_id
    db.session.delete(module)
    db.session.commit()
    flash('Module deleted successfully!', 'success')
    return redirect(url_for('admin.course_modules', course_id=course_id))

# Lesson Management
@bp.route('/module/<int:module_id>/lessons')
@login_required
def module_lessons(module_id):
    module = Module.query.get_or_404(module_id)
    lessons = Lesson.query.filter_by(module_id=module_id).order_by(Lesson.order).all()
    return render_template('admin/lessons.html', title='Manage Lessons', module=module, lessons=lessons)

@bp.route('/module/<int:module_id>/lesson/new', methods=['GET', 'POST'])
@login_required
def new_lesson(module_id):
    module = Module.query.get_or_404(module_id)
    form = LessonForm()
    if form.validate_on_submit():
        lesson = Lesson(
            title=form.title.data,
            content=form.content.data,
            duration=int(form.duration.data) if form.duration.data else None,
            order=int(form.order.data),
            module_id=module_id
        )
        
        if form.video_file.data:
            video_file = save_video(form.video_file.data)
            lesson.video_file = video_file
        
        db.session.add(lesson)
        db.session.commit()
        flash('Lesson created successfully!', 'success')
        return redirect(url_for('admin.module_lessons', module_id=module_id))
    
    return render_template('admin/lesson_form.html', title='New Lesson', form=form, module=module)

@bp.route('/lesson/<int:lesson_id>', methods=['GET', 'POST'])
@login_required
def edit_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    form = LessonForm()
    
    if form.validate_on_submit():
        lesson.title = form.title.data
        lesson.content = form.content.data
        lesson.duration = int(form.duration.data) if form.duration.data else None
        lesson.order = int(form.order.data)
        
        if form.video_file.data:
            if lesson.video_file:
                delete_video(lesson.video_file)
            video_file = save_video(form.video_file.data)
            lesson.video_file = video_file
        
        db.session.commit()
        flash('Lesson updated successfully!', 'success')
        return redirect(url_for('admin.module_lessons', module_id=lesson.module_id))
    
    elif request.method == 'GET':
        form.title.data = lesson.title
        form.content.data = lesson.content
        form.duration.data = str(lesson.duration) if lesson.duration else ''
        form.order.data = str(lesson.order)
    
    return render_template('admin/lesson_form.html', title='Edit Lesson', form=form, lesson=lesson, module=lesson.module)

@bp.route('/lesson/<int:lesson_id>/delete', methods=['POST'])
@login_required
def delete_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    module_id = lesson.module_id
    
    if lesson.video_file:
        delete_video(lesson.video_file)
    
    db.session.delete(lesson)
    db.session.commit()
    flash('Lesson deleted successfully!', 'success')
    return redirect(url_for('admin.module_lessons', module_id=module_id))

# Category Management
@bp.route('/categories')
@login_required
def categories():
    categories = Category.query.order_by(Category.name).all()
    return render_template('admin/categories.html', 
                         title='Manage Categories', 
                         categories=categories)

@bp.route('/category/new', methods=['GET', 'POST'])
@login_required
def new_category():
    form = CategoryForm()
    if form.validate_on_submit():
        category = Category(
            name=form.name.data,
            description=form.description.data
        )
        db.session.add(category)
        db.session.commit()
        flash('Category created successfully!', 'success')
        return redirect(url_for('admin.categories'))
    
    return render_template('admin/category_form.html', 
                         title='New Category', 
                         form=form)

@bp.route('/category/<int:category_id>', methods=['GET', 'POST'])
@login_required
def edit_category(category_id):
    category = Category.query.get_or_404(category_id)
    form = CategoryForm()
    
    if form.validate_on_submit():
        category.name = form.name.data
        category.description = form.description.data
        db.session.commit()
        flash('Category updated successfully!', 'success')
        return redirect(url_for('admin.categories'))
    
    elif request.method == 'GET':
        form.name.data = category.name
        form.description.data = category.description
    
    return render_template('admin/category_form.html', 
                         title='Edit Category', 
                         form=form, 
                         category=category)

@bp.route('/category/<int:category_id>/delete', methods=['POST'])
@login_required
def delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    
    # Check if category is being used by any courses
    if category.courses:
        flash('Cannot delete category that has associated courses!', 'danger')
        return redirect(url_for('admin.categories'))
    
    db.session.delete(category)
    db.session.commit()
    flash('Category deleted successfully!', 'success')
    return redirect(url_for('admin.categories'))

# Document Management
@bp.route('/lesson/<int:lesson_id>/documents')
@login_required
def lesson_documents(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    documents = Document.query.filter_by(lesson_id=lesson_id).order_by(Document.order).all()
    return render_template('admin/documents.html', title='Manage Documents', lesson=lesson, documents=documents)

@bp.route('/lesson/<int:lesson_id>/document/new', methods=['GET', 'POST'])
@login_required
def new_document(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    form = DocumentForm()
    if form.validate_on_submit():
        document = Document(
            title=form.title.data,
            description=form.description.data,
            order=int(form.order.data),
            lesson_id=lesson_id
        )
        
        if form.document_file.data:
            file_path, file_size = save_document(form.document_file.data)
            document.file_path = file_path
            document.file_size = file_size
            document.file_type = form.document_file.data.filename.rsplit('.', 1)[1].lower()
        
        db.session.add(document)
        db.session.commit()
        flash('Document ajouté avec succès!', 'success')
        return redirect(url_for('admin.lesson_documents', lesson_id=lesson_id))
    
    return render_template('admin/document_form.html', title='Nouveau Document', form=form, lesson=lesson)

@bp.route('/document/<int:document_id>', methods=['GET', 'POST'])
@login_required
def edit_document(document_id):
    document = Document.query.get_or_404(document_id)
    form = DocumentForm()
    
    if form.validate_on_submit():
        document.title = form.title.data
        document.description = form.description.data
        document.order = int(form.order.data)
        
        if form.document_file.data:
            if document.file_path:
                delete_document(document.file_path)
            file_path, file_size = save_document(form.document_file.data)
            document.file_path = file_path
            document.file_size = file_size
            document.file_type = form.document_file.data.filename.rsplit('.', 1)[1].lower()
        
        db.session.commit()
        flash('Document mis à jour avec succès!', 'success')
        return redirect(url_for('admin.lesson_documents', lesson_id=document.lesson_id))
    
    elif request.method == 'GET':
        form.title.data = document.title
        form.description.data = document.description
        form.order.data = str(document.order)
    
    return render_template('admin/document_form.html', title='Modifier Document', form=form, document=document, lesson=document.lesson)

@bp.route('/document/<int:document_id>/delete', methods=['POST'])
@login_required
def delete_document_route(document_id):
    document = Document.query.get_or_404(document_id)
    lesson_id = document.lesson_id
    
    if document.file_path:
        delete_document(document.file_path)
    
    db.session.delete(document)
    db.session.commit()
    flash('Document supprimé avec succès!', 'success')
    return redirect(url_for('admin.lesson_documents', lesson_id=lesson_id))

# Quiz Management
@bp.route('/lesson/<int:lesson_id>/quizzes')
@login_required
def lesson_quizzes(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    quizzes = Quiz.query.filter_by(lesson_id=lesson_id).order_by(Quiz.order).all()
    return render_template('admin/quizzes.html', title='Manage Quizzes', lesson=lesson, quizzes=quizzes)

@bp.route('/lesson/<int:lesson_id>/quiz/new', methods=['GET', 'POST'])
@login_required
def new_quiz(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    form = QuizForm()
    if form.validate_on_submit():
        quiz = Quiz(
            title=form.title.data,
            description=form.description.data,
            passing_score=int(form.passing_score.data),
            order=int(form.order.data),
            lesson_id=lesson_id
        )
        db.session.add(quiz)
        db.session.commit()
        flash('Quiz créé avec succès!', 'success')
        return redirect(url_for('admin.lesson_quizzes', lesson_id=lesson_id))
    
    return render_template('admin/quiz_form.html', title='Nouveau Quiz', form=form, lesson=lesson)

@bp.route('/quiz/<int:quiz_id>', methods=['GET', 'POST'])
@login_required
def edit_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    form = QuizForm()
    
    if form.validate_on_submit():
        quiz.title = form.title.data
        quiz.description = form.description.data
        quiz.passing_score = int(form.passing_score.data)
        quiz.order = int(form.order.data)
        db.session.commit()
        flash('Quiz mis à jour avec succès!', 'success')
        return redirect(url_for('admin.lesson_quizzes', lesson_id=quiz.lesson_id))
    
    elif request.method == 'GET':
        form.title.data = quiz.title
        form.description.data = quiz.description
        form.passing_score.data = str(quiz.passing_score)
        form.order.data = str(quiz.order)
    
    return render_template('admin/quiz_form.html', title='Modifier Quiz', form=form, quiz=quiz, lesson=quiz.lesson)

@bp.route('/quiz/<int:quiz_id>/delete', methods=['POST'])
@login_required
def delete_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    lesson_id = quiz.lesson_id
    db.session.delete(quiz)
    db.session.commit()
    flash('Quiz supprimé avec succès!', 'success')
    return redirect(url_for('admin.lesson_quizzes', lesson_id=lesson_id))

# Quiz Question Management
@bp.route('/quiz/<int:quiz_id>/questions')
@login_required
def quiz_questions(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = QuizQuestion.query.filter_by(quiz_id=quiz_id).order_by(QuizQuestion.order).all()
    return render_template('admin/quiz_questions.html', title='Manage Questions', quiz=quiz, questions=questions)

@bp.route('/quiz/<int:quiz_id>/question/new', methods=['GET', 'POST'])
@login_required
def new_question(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    form = QuizQuestionForm()
    if form.validate_on_submit():
        question = QuizQuestion(
            question_text=form.question_text.data,
            question_type=form.question_type.data,
            order=int(form.order.data),
            quiz_id=quiz_id
        )
        db.session.add(question)
        db.session.commit()
        flash('Question créée avec succès!', 'success')
        return redirect(url_for('admin.edit_question_options', question_id=question.id))
    
    return render_template('admin/question_form.html', title='Nouvelle Question', form=form, quiz=quiz)

@bp.route('/question/<int:question_id>', methods=['GET', 'POST'])
@login_required
def edit_question(question_id):
    question = QuizQuestion.query.get_or_404(question_id)
    form = QuizQuestionForm()
    
    if form.validate_on_submit():
        question.question_text = form.question_text.data
        question.question_type = form.question_type.data
        question.order = int(form.order.data)
        db.session.commit()
        flash('Question mise à jour avec succès!', 'success')
        return redirect(url_for('admin.quiz_questions', quiz_id=question.quiz_id))
    
    elif request.method == 'GET':
        form.question_text.data = question.question_text
        form.question_type.data = question.question_type
        form.order.data = str(question.order)
    
    return render_template('admin/question_form.html', title='Modifier Question', form=form, question=question, quiz=question.quiz)

@bp.route('/question/<int:question_id>/options', methods=['GET', 'POST'])
@login_required
def edit_question_options(question_id):
    question = QuizQuestion.query.get_or_404(question_id)
    
    if request.method == 'POST':
        # Delete existing options
        QuizOption.query.filter_by(question_id=question_id).delete()
        
        # Add new options
        option_texts = request.form.getlist('option_text[]')
        is_correct_list = request.form.getlist('is_correct[]')
        
        for i, text in enumerate(option_texts):
            if text.strip():
                option = QuizOption(
                    option_text=text,
                    is_correct=(str(i) in is_correct_list),
                    order=i,
                    question_id=question_id
                )
                db.session.add(option)
        
        db.session.commit()
        flash('Options enregistrées avec succès!', 'success')
        return redirect(url_for('admin.quiz_questions', quiz_id=question.quiz_id))
    
    return render_template('admin/question_options.html', title='Options de Question', question=question)

@bp.route('/question/<int:question_id>/delete', methods=['POST'])
@login_required
def delete_question(question_id):
    question = QuizQuestion.query.get_or_404(question_id)
    quiz_id = question.quiz_id
    db.session.delete(question)
    db.session.commit()
    flash('Question supprimée avec succès!', 'success')
    return redirect(url_for('admin.quiz_questions', quiz_id=quiz_id))
