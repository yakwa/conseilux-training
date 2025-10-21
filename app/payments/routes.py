from flask import render_template, redirect, url_for, flash, request, current_app, jsonify
from flask_login import login_required, current_user
from app.payments import bp
from app.models import Course, Payment, Enrollment
from app import db
import secrets
from datetime import datetime
import requests
import json

@bp.route('/initiate/<int:course_id>', methods=['GET', 'POST'])
@login_required
def initiate_payment(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Vérifier si le cours est gratuit
    if course.price == 0:
        flash('Ce cours est gratuit!', 'info')
        return redirect(url_for('main.enroll_course', course_id=course_id))
    
    # Vérifier si déjà inscrit
    existing_enrollment = Enrollment.query.filter_by(
        user_id=current_user.id,
        course_id=course_id
    ).first()
    
    if existing_enrollment:
        flash('Vous êtes déjà inscrit à ce cours!', 'info')
        return redirect(url_for('courses.player', course_id=course_id))
    
    if request.method == 'POST':
        phone_number = request.form.get('phone_number')
        payment_method = request.form.get('payment_method', 'mobile_money')
        
        if not phone_number:
            flash('Veuillez entrer votre numéro de téléphone', 'danger')
            return render_template('payments/initiate.html', course=course)
        
        # Créer une transaction
        transaction_id = f"TXN-{secrets.token_hex(8).upper()}"
        
        payment = Payment(
            amount=course.price,
            currency='USD',
            payment_method=payment_method,
            phone_number=phone_number,
            transaction_id=transaction_id,
            status='pending',
            user_id=current_user.id,
            course_id=course_id
        )
        db.session.add(payment)
        db.session.commit()
        
        # Préparer les données pour l'API PayGate
        paygate_data = {
            'reference': transaction_id,
            'amount': course.price,
            'currency': 'USD',
            'return_url': current_app.config['PAYGATE_RETURN_URL'],
            'notify_url': current_app.config['PAYGATE_NOTIFY_URL'],
            'customer': {
                'email': current_user.email,
                'phone': phone_number,
                'first_name': current_user.username,
            },
            'payment_method': payment_method,
            'metadata': {
                'user_id': current_user.id,
                'course_id': course_id,
                'course_title': course.title
            }
        }
        
        # Headers avec la clé API
        headers = {
            'Authorization': f'Bearer {current_app.config["PAYGATE_API_KEY"]}',
            'Content-Type': 'application/json'
        }
        
        # Envoyer la requête à PayGate
        try:
            response = requests.post(
                f"{current_app.config['PAYGATE_API_URL']}/payments",
                json=paygate_data,
                headers=headers,
                timeout=30
            )
            
            if response.status_code in [200, 201]:
                response_data = response.json()
                
                if response_data.get('payment_url'):
                    payment.paygate_reference = response_data.get('payment_id')
                    db.session.commit()
                    
                    # Rediriger vers la page de paiement PayGate
                    return redirect(response_data['payment_url'])
                else:
                    payment.status = 'failed'
                    payment.error_message = response_data.get('message', 'Erreur inconnue')
                    db.session.commit()
                    flash('Erreur lors de l\'initialisation du paiement', 'danger')
            else:
                payment.status = 'failed'
                error_msg = response.json().get('message', f'HTTP {response.status_code}')
                payment.error_message = error_msg
                db.session.commit()
                flash(f'Erreur: {error_msg}', 'danger')
                
        except Exception as e:
            payment.status = 'failed'
            payment.error_message = str(e)
            db.session.commit()
            flash('Erreur lors du traitement du paiement', 'danger')
        
        return redirect(url_for('payments.initiate_payment', course_id=course_id))
    
    return render_template('payments/initiate.html', course=course)

@bp.route('/return')
def payment_return():
    """Page de retour après paiement"""
    transaction_id = request.args.get('reference') or request.args.get('transaction_id')
    payment_id = request.args.get('payment_id')
    
    if not transaction_id:
        flash('Transaction invalide', 'danger')
        return redirect(url_for('main.index'))
    
    payment = Payment.query.filter_by(transaction_id=transaction_id).first()
    
    if not payment:
        flash('Paiement introuvable', 'danger')
        return redirect(url_for('main.index'))
    
    # Vérifier le statut du paiement via l'API PayGate
    headers = {
        'Authorization': f'Bearer {current_app.config["PAYGATE_API_KEY"]}',
        'Content-Type': 'application/json'
    }
    
    try:
        # Utiliser payment_id ou transaction_id pour récupérer le statut
        lookup_id = payment.paygate_reference or payment_id or transaction_id
        response = requests.get(
            f"{current_app.config['PAYGATE_API_URL']}/payments/{lookup_id}",
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            response_data = response.json()
            status = response_data.get('status', '').lower()
            
            if status in ['completed', 'success', 'approved']:
                payment.status = 'completed'
                payment.completed_at = datetime.utcnow()
                
                # Créer l'inscription si elle n'existe pas
                existing_enrollment = Enrollment.query.filter_by(
                    user_id=payment.user_id,
                    course_id=payment.course_id
                ).first()
                
                if not existing_enrollment:
                    enrollment = Enrollment(
                        user_id=payment.user_id,
                        course_id=payment.course_id
                    )
                    db.session.add(enrollment)
                
                db.session.commit()
                
                flash('Paiement réussi! Vous êtes maintenant inscrit au cours.', 'success')
                return redirect(url_for('courses.player', course_id=payment.course_id))
            elif status in ['pending', 'processing']:
                flash('Votre paiement est en cours de traitement. Veuillez patienter.', 'info')
            else:
                payment.status = 'failed'
                payment.error_message = response_data.get('message', f'Transaction refusée (Status: {status})')
                db.session.commit()
                flash('Le paiement a échoué. Veuillez réessayer.', 'danger')
        else:
            flash('Erreur lors de la vérification du paiement', 'danger')
    except Exception as e:
        flash(f'Erreur lors de la vérification: {str(e)}', 'danger')
    
    return redirect(url_for('main.course_detail', course_id=payment.course_id))

@bp.route('/notify', methods=['POST'])
def payment_notify():
    """Webhook pour les notifications PayGate"""
    # Vérifier que la requête vient de PayGate (vérification de l'API key dans le header)
    auth_header = request.headers.get('Authorization', '')
    
    # PayGate devrait envoyer un token ou signature dans le webhook
    # Pour l'instant, on accepte toutes les requêtes (à sécuriser en production)
    
    try:
        data = request.get_json()
        
        transaction_id = data.get('reference') or data.get('transaction_id')
        status = data.get('status', '').lower()
        payment_id = data.get('payment_id')
        
        if not transaction_id:
            return jsonify({'error': 'Missing transaction_id'}), 400
        
        payment = Payment.query.filter_by(transaction_id=transaction_id).first()
        
        if payment:
            if payment_id:
                payment.paygate_reference = payment_id
            
            if status in ['completed', 'success', 'approved']:
                payment.status = 'completed'
                payment.completed_at = datetime.utcnow()
                
                # Créer l'inscription si elle n'existe pas
                existing_enrollment = Enrollment.query.filter_by(
                    user_id=payment.user_id,
                    course_id=payment.course_id
                ).first()
                
                if not existing_enrollment:
                    enrollment = Enrollment(
                        user_id=payment.user_id,
                        course_id=payment.course_id
                    )
                    db.session.add(enrollment)
            elif status in ['failed', 'declined', 'rejected']:
                payment.status = 'failed'
                payment.error_message = data.get('message', f'Transaction status: {status}')
            elif status in ['cancelled', 'canceled']:
                payment.status = 'cancelled'
            
            db.session.commit()
            return jsonify({'status': 'success'}), 200
        else:
            return jsonify({'error': 'Payment not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/status/<int:payment_id>')
@login_required
def payment_status(payment_id):
    """Vérifier le statut d'un paiement"""
    payment = Payment.query.get_or_404(payment_id)
    
    # Vérifier que c'est le paiement de l'utilisateur
    if payment.user_id != current_user.id:
        flash('Accès non autorisé', 'danger')
        return redirect(url_for('main.index'))
    
    return render_template('payments/status.html', payment=payment)

@bp.route('/history')
@login_required
def payment_history():
    """Historique des paiements de l'utilisateur"""
    payments = Payment.query.filter_by(user_id=current_user.id).order_by(Payment.created_at.desc()).all()
    return render_template('payments/history.html', payments=payments)
