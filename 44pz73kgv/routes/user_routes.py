from flask import Blueprint
from controllers.user_controller import get_users, get_user, add_user, delete_user, update_user

user_bp = Blueprint('users', __name__)

user_bp.route('/users', methods=["GET"])(get_users)
user_bp.route('/users/<id>', methods=["GET"])(get_user)
user_bp.route('/users', methods=["POST"])(add_user)
user_bp.route('/users/<id>', methods=["POST"])(update_user)
user_bp.route('/users/<id>', methods=["DELETE"])(delete_user)