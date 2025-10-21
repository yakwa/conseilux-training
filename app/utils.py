import os
import secrets
from flask import current_app
try:
    from PIL import Image  # optional
except Exception:
    Image = None

IMAGE_SIZES = {
    'course_images': (800, 450),
    'avatars': (256, 256)
}

def save_picture(form_picture, subfolder='course_images'):
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_fn = random_hex + f_ext
    folder_path = os.path.join(current_app.root_path, 'static', 'uploads', subfolder)
    os.makedirs(folder_path, exist_ok=True)
    picture_path = os.path.join(folder_path, picture_fn)

    try:
        output_size = IMAGE_SIZES.get(subfolder)
        if Image and output_size:
            img = Image.open(form_picture)
            img.thumbnail(output_size)
            img.save(picture_path)
        else:
            form_picture.save(picture_path)
    except Exception:
        # fallback to raw save
        form_picture.save(picture_path)

    # Return web path relative to static
    return f"uploads/{subfolder}/{picture_fn}"


def delete_picture(picture_rel_path, subfolder='course_images'):
    # picture_rel_path like 'uploads/course_images/abc.jpg'
    try:
        picture_path = os.path.join(current_app.root_path, 'static', picture_rel_path)
        if os.path.exists(picture_path):
            os.remove(picture_path)
    except Exception:
        pass


def save_video(form_video, subfolder='videos'):
    """Save uploaded video file"""
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_video.filename)
    video_fn = random_hex + f_ext
    folder_path = os.path.join(current_app.root_path, 'static', 'uploads', subfolder)
    os.makedirs(folder_path, exist_ok=True)
    video_path = os.path.join(folder_path, video_fn)
    
    # Save video file directly without processing
    form_video.save(video_path)
    
    # Return web path relative to static
    return f"uploads/{subfolder}/{video_fn}"


def delete_video(video_rel_path):
    """Delete video file"""
    try:
        video_path = os.path.join(current_app.root_path, 'static', video_rel_path)
        if os.path.exists(video_path):
            os.remove(video_path)
    except Exception:
        pass


def save_document(form_document, subfolder='documents'):
    """Save uploaded document file"""
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_document.filename)
    doc_fn = random_hex + f_ext
    folder_path = os.path.join(current_app.root_path, 'static', 'uploads', subfolder)
    os.makedirs(folder_path, exist_ok=True)
    doc_path = os.path.join(folder_path, doc_fn)
    
    # Save document file
    form_document.save(doc_path)
    
    # Get file size
    file_size = os.path.getsize(doc_path)
    
    # Return web path relative to static and file size
    return f"uploads/{subfolder}/{doc_fn}", file_size


def delete_document(doc_rel_path):
    """Delete document file"""
    try:
        doc_path = os.path.join(current_app.root_path, 'static', doc_rel_path)
        if os.path.exists(doc_path):
            os.remove(doc_path)
    except Exception:
        pass
