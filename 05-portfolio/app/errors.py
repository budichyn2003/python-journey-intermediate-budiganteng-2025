from flask import render_template

def not_found_error(error):
    return render_template('error/404.html'), 404

def internal_error(error):
    return render_template('error/500.html'), 500