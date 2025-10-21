from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, FloatField, FileField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Email, Optional
from flask_wtf.file import FileField, FileAllowed
from app.models import Category

class CourseForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Description', validators=[DataRequired()])
    price = FloatField('Price', validators=[DataRequired()])
    category = SelectField('Category', coerce=int, validators=[DataRequired()])
    image = FileField('Course Image', validators=[
        FileAllowed(['jpg', 'png'], 'Images only!')])
    is_published = BooleanField('Publish')
    submit = SubmitField('Save')
    
    def __init__(self, *args, **kwargs):
        super(CourseForm, self).__init__(*args, **kwargs)
        self.category.choices = [(c.id, c.name) for c in Category.query.order_by('name').all()]

class ModuleForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Description', validators=[Optional()])
    order = StringField('Order', validators=[DataRequired()], default=0)
    submit = SubmitField('Save Module')

class LessonForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=100)])
    content = TextAreaField('Content')
    video_file = FileField('Video File', validators=[
        FileAllowed(['mp4', 'webm', 'ogg', 'mov', 'avi'], 'Videos only!')])
    duration = StringField('Duration (minutes)', validators=[Optional()])
    order = StringField('Order', validators=[DataRequired()], default=0)
    is_free = BooleanField('Free Preview')
    submit = SubmitField('Save Lesson')

class CategoryForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=50)])
    description = TextAreaField('Description', validators=[Optional()])
    submit = SubmitField('Save Category')

class UserForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(max=64)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    is_admin = BooleanField('Admin')
    is_active = BooleanField('Active', default=True)
    submit = SubmitField('Save User')

class DocumentForm(FlaskForm):
    title = StringField('Titre', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Description', validators=[Optional()])
    document_file = FileField('Fichier', validators=[
        FileAllowed(['pdf', 'doc', 'docx', 'ppt', 'pptx', 'xls', 'xlsx', 'txt', 'zip'], 'Documents uniquement!')])
    order = StringField('Ordre', validators=[DataRequired()], default='0')
    submit = SubmitField('Enregistrer')

class QuizForm(FlaskForm):
    title = StringField('Titre', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Description', validators=[Optional()])
    passing_score = StringField('Score de réussite (%)', validators=[DataRequired()], default='70')
    order = StringField('Ordre', validators=[DataRequired()], default='0')
    submit = SubmitField('Enregistrer')

class QuizQuestionForm(FlaskForm):
    question_text = TextAreaField('Question', validators=[DataRequired()])
    question_type = SelectField('Type', choices=[
        ('multiple_choice', 'Choix multiple'),
        ('true_false', 'Vrai/Faux')
    ], validators=[DataRequired()])
    order = StringField('Ordre', validators=[DataRequired()], default='0')
    submit = SubmitField('Enregistrer')
