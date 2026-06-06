from app import db
from app.models.user import User


def get_user_by_username(username):
    return User.query.filter_by(username=username).first()


def get_user_by_id(user_id):
    return db.session.get(User, user_id)


def create_user(username, password, real_name, role="staff"):
    user = User(username=username, real_name=real_name, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user


def list_users():
    return User.query.all()


def update_user(user_id, **kwargs):
    user = db.session.get(User, user_id)
    if not user:
        return None
    for key, value in kwargs.items():
        if hasattr(user, key) and key != "password_hash":
            setattr(user, key, value)
    db.session.commit()
    return user


def delete_user(user_id):
    user = db.session.get(User, user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
    return user
