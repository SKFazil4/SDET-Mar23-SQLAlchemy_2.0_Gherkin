import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from sqlalchemy import insert, update, delete, select
from SQLServer_code import User, Profile, Post, Tag, PostTag, engine, session

scenarios("../feature/user_post_management.feature")


# -------------------- Given Steps --------------------

@given(parsers.parse('I have user data with username "{user_name}" and email "{user_mail}"'))
def user_data(context, user_name, user_mail):
    context["user"] = {"username": user_name, "email": user_mail}


@given(parsers.parse('I have profile data with bio "{bio}"'))
def profile_data(context, bio):
    context["user_bio"] =  {"bio": bio}

@given(parsers.parse('I have an existing user with username "{username}"'))
def existing_user(context, username):
    stmt = select(User).where(User.username == username)
    context["existing_user"] = session.execute(stmt).scalar_one()


@given(parsers.parse('I have an existing post titled "{title}"'))
def existing_post(context, title):
    stmt = select(Post).where(Post.title == title)
    context["post"] = session.execute(stmt).scalar_one()


# -------------------- When Steps --------------------

@when('I insert the user and profile using SQL Expressions')
def insert_user_profile(context):
    user = context["user"]
    user_bio = context["user_bio"]

    # Insert user
    stmt_user = insert(User).values(username = user["username"], email = user["email"])
    result = session.execute(stmt_user)
    user_id = result.inserted_primary_key[0]

    # Insert profile
    stmt_profile = insert(Profile).values(user_id=user_id, bio = user_bio["bio"])
    session.execute(stmt_profile)
    session.commit()



@when(parsers.parse('I update the user\'s email to "{email}" using SQL Expressions'))
def update_user_email(context, email):
    current_user = context["existing_user"]
    stmt = update(User).where(User.id == current_user.id).values(email=email)
    session.execute(stmt)
    session.commit()



@when('I delete the post using SQL Expressions')
def delete_post(context):
    current_post = context["post"]
    # Delete dependent rows first
    session.execute(
        delete(PostTag).where(PostTag.post_id == current_post.id)
    )
    stmt = delete(Post).where(Post.id == current_post.id)
    session.execute(stmt)
    session.commit()


# -------------------- Then Steps --------------------

@then('the user and profile should exist in the database')
def check_user_profile(context):
    user = context["user"]
    stmt_user = select(User).where(User.username == user["username"])
    stmt_profile = select(Profile).join(User).where(User.username == user["username"])
    user_in_db = session.execute(stmt_user).scalar_one_or_none()
    profile_in_db = session.execute(stmt_profile).scalar_one_or_none()
    assert user_in_db is not None
    assert profile_in_db is not None


@then(parsers.parse('the user\'s email should be updated in the database as "{email}"'))
def check_user_email(context, email):
    current_user = context["existing_user"]
    stmt = select(User).where(User.id == current_user.id)
    user_in_db = session.execute(stmt).scalar_one()
    assert user_in_db.email == email



@then('the post should no longer exist in the database')
def check_post_deleted(context):
    current_post = context["post"]
    stmt = select(Post).where(Post.id == current_post.id)
    post_in_db = session.execute(stmt).scalar_one_or_none()
    assert post_in_db is None
