from flask import render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from app import db
from app.main import bp
from app.models import Course, Enrollment

@bp.route('/')
def index():
    # Get featured courses (you can modify the query as needed)
    featured_courses = Course.query.filter_by(is_published=True)\
        .order_by(Course.created_at.desc()).limit(8).all()
    return render_template('main/index.html', 
                         title='Home',
                         featured_courses=featured_courses)

@bp.route('/courses')
def courses():
    page = request.args.get('page', 1, type=int)
    category_id = request.args.get('category', type=int)
    q = request.args.get('q', '', type=str)
    
    query = Course.query.filter_by(is_published=True)
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    if q:
        like = f"%{q}%"
        query = query.filter((Course.title.ilike(like)) | (Course.description.ilike(like)))
    
    courses = query.order_by(Course.created_at.desc()).paginate(
        page=page, per_page=current_app.config['COURSES_PER_PAGE'], error_out=False)
    
    return render_template('main/courses.html', 
                         title='All Courses',
                         courses=courses)

@bp.route('/course/<int:course_id>')
@login_required
def course_detail(course_id):
    course = Course.query.get_or_404(course_id)
    is_enrolled = Enrollment.query.filter_by(
        user_id=current_user.id, 
        course_id=course_id
    ).first() is not None
    
    return render_template('main/course_detail.html', 
                         title=course.title,
                         course=course,
                         is_enrolled=is_enrolled)

@bp.route('/enroll/<int:course_id>', methods=['POST'])
@login_required
def enroll_course(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Check if already enrolled
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.id, 
        course_id=course_id
    ).first()
    
    if enrollment:
        flash('You are already enrolled in this course!', 'info')
        return redirect(url_for('main.course_detail', course_id=course_id))
    
    # Create new enrollment
    enrollment = Enrollment(user_id=current_user.id, course_id=course_id)
    db.session.add(enrollment)
    db.session.commit()
    
    flash(f'Successfully enrolled in {course.title}!', 'success')
    return redirect(url_for('main.learning'))

@bp.route('/learning')
@login_required
def learning():
    # Get all courses the current user is enrolled in
    enrollments = Enrollment.query.filter_by(user_id=current_user.id).all()
    return render_template('main/learning.html', 
                         title='My Learning',
                         enrollments=enrollments)

@bp.route('/profile')
@login_required
def profile():
    return render_template('main/profile.html', title='My Profile')
