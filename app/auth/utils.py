from flask import url_for, current_app

# Placeholder email sender. Integrate Flask-Mail or external provider later.
def send_reset_email(user):
    token = user.get_reset_token()
    reset_url = url_for('auth.reset_password', token=token, _external=True)
    current_app.logger.info(f"Password reset for {user.email}: {reset_url}")
    # In production, send email with reset_url.
