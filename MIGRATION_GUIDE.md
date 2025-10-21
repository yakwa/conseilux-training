# Migration Guide: YouTube Links → Video Upload System

## Changes Made

This migration replaces the YouTube link system with a direct video upload feature. Users can now upload videos directly to the platform instead of linking to YouTube.

### Database Changes
- **Lesson model**: `video_url` column renamed to `video_file`
- The column now stores the path to uploaded video files instead of YouTube URLs

### New Features
1. **Video Upload**: Admins can upload videos (MP4, WebM, OGG, MOV, AVI) up to 500MB
2. **HTML5 Video Player**: Videos play directly on the platform using native HTML5 player
3. **Module & Lesson Management**: Complete admin interface for managing course content

## Migration Steps

### 1. Run the Database Migration
```bash
python migrate_video_column.py
```

This script will:
- Rename the `video_url` column to `video_file` in the lessons table
- Preserve all existing data

### 2. Create Upload Directories
The system will automatically create the necessary directories when you upload your first video:
- `app/static/uploads/videos/`

### 3. Update Existing Content
If you have existing lessons with YouTube URLs, you'll need to:
1. Download the videos from YouTube
2. Re-upload them through the admin interface

### 4. Start the Application
```bash
python run.py
```

## Admin Interface

### Managing Courses
1. Go to `/admin` and log in
2. Navigate to **Courses**
3. Click **Modules** next to any course

### Adding Modules
1. In the course modules page, click **Nouveau Module**
2. Fill in the title, description, and order
3. Click **Save Module**

### Adding Lessons with Videos
1. In the module page, click **Leçons**
2. Click **Nouvelle Leçon**
3. Fill in the lesson details
4. Upload a video file (MP4 recommended for best compatibility)
5. Set the duration and order
6. Click **Save Lesson**

## Video Player Features

### Course Detail Page
- Shows a preview of the first lesson's video
- Lists all modules and lessons

### Course Player
- Full-screen video player
- Sidebar with course navigation
- Click any lesson to switch videos
- Lesson content displayed below the video

## Technical Details

### Supported Video Formats
- MP4 (recommended)
- WebM
- OGG
- MOV
- AVI

### File Size Limit
- Maximum: 500MB per video

### Storage Location
- Videos are stored in: `app/static/uploads/videos/`
- Files are renamed with random hex strings for security

### Video Deletion
- When a lesson is deleted, its video file is automatically removed
- When updating a lesson with a new video, the old video is automatically deleted

## Troubleshooting

### Video Not Playing
- Ensure the video format is supported (MP4 works best)
- Check that the file was uploaded successfully
- Verify the file exists in `app/static/uploads/videos/`

### Upload Fails
- Check file size (must be under 500MB)
- Ensure the upload directory has write permissions
- Verify the file format is allowed

### Migration Issues
- Backup your database before running the migration
- If migration fails, restore from backup and check the error message
- Ensure no other process is using the database during migration
