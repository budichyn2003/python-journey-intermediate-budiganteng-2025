from flask import Blueprint, render_template, flash, redirect, url_for, request, current_app as app, abort
from app.utils import send_email
from app.forms import ContactForm
import json
import os
from datetime import datetime

main_bp = Blueprint('main', __name__)

def load_projects():
    project_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'content', 'projects.json')
    with open(project_path) as f:
        return json.load(f)

def load_blog_posts():
    blog_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'content', 'blog_posts.json')
    with open(blog_path) as f:
        return json.load(f)

@main_bp.route('/')
def index():
    projects = load_projects()
    try:
        blog_posts = load_blog_posts()
    except:
        blog_posts = []
    return render_template('index.html', 
                         featured_projects=projects[:3],
                         latest_posts=blog_posts[:3])

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/projects')
def projects():
    projects = load_projects()
    return render_template('projects.html', projects=projects)

@main_bp.route('/blog')
def blog():
    posts = load_blog_posts()
    page = request.args.get('page', 1, type=int)
    per_page = 6
    total = len(posts)
    start = (page - 1) * per_page
    end = start + per_page
    posts_page = posts[start:end]
    
    pagination = {
        'page': page,
        'per_page': per_page,
        'total': total,
        'pages': (total + per_page - 1) // per_page,
        'has_prev': page > 1,
        'has_next': end < total,
        'prev_num': page - 1,
        'next_num': page + 1
    }
    
    return render_template('blog.html', 
                         posts=posts_page,
                         pagination=pagination)

@main_bp.route('/blog/<int:post_id>')
def blog_post(post_id):
    posts = load_blog_posts()
    post = next((p for p in posts if p['id'] == post_id), None)
    if post is None:
        return render_template('errors/404.html'), 404
        
    # Get related posts (same category or shared tags)
    related_posts = [
        p for p in posts
        if p['id'] != post_id and (
            p['category'] == post['category'] or
            any(tag in post.get('tags', []) for tag in p.get('tags', []))
        )
    ][:2]
    
    return render_template('blog_post.html', 
                         post=post,
                         related_posts=related_posts)

@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        try:
            send_email(
                subject=f"Portfolio Contact: {form.subject.data}",
                sender=form.email.data,
                recipients=[app.config['MAIL_DEFAULT_RECEIVER']],
                text_body=f"""
                From: {form.name.data} <{form.email.data}>
                Subject: {form.subject.data}

                Message:
                {form.message.data}
                """
            )
            flash('Your message has been sent successfully!', 'success')
            return redirect(url_for('main.contact'))
        except Exception as e:
            flash('An error occurred while sending your message. Please try again later.', 'error')
    return render_template('contact.html', form=form)
    
    return render_template('pages/contact.html', form=form)