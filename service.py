from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": "users_all"},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": "users_one"},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    password: str = raw_data.password
    role: str = raw_data.role

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "phone": phone,
        "password": password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": "users_inserted_record"},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    password: str = raw_data.password
    role: str = raw_data.role

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "email": email,
            "phone": phone,
            "user_id": user_id,
            "password": password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": "users_edited_record"},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": "users_deleted"},
    }
    return res


async def get_loan_applications(db: Session):

    query = db.query(models.LoanApplications)

    loan_applications_all = query.all()
    loan_applications_all = (
        [new_data.to_dict() for new_data in loan_applications_all]
        if loan_applications_all
        else loan_applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_all": "loan_applications_all"},
    }
    return res


async def get_loan_applications_loan_id(db: Session, loan_id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))

    loan_applications_one = query.first()

    loan_applications_one = (
        (
            loan_applications_one.to_dict()
            if hasattr(loan_applications_one, "to_dict")
            else vars(loan_applications_one)
        )
        if loan_applications_one
        else loan_applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_one": "loan_applications_one"},
    }
    return res


async def post_loan_applications(db: Session, raw_data: schemas.PostLoanApplications):
    user_id: int = raw_data.user_id
    loan_amount: str = raw_data.loan_amount
    purpose: str = raw_data.purpose
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "status": status,
        "purpose": purpose,
        "user_id": user_id,
        "created_at": created_at,
        "loan_amount": loan_amount,
    }
    new_loan_applications = models.LoanApplications(**record_to_be_added)
    db.add(new_loan_applications)
    db.commit()
    db.refresh(new_loan_applications)
    loan_applications_inserted_record = new_loan_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_applications_inserted_record": "loan_applications_inserted_record"
        },
    }
    return res


async def put_loan_applications_loan_id(
    db: Session, raw_data: schemas.PutLoanApplicationsLoanId
):
    loan_id: int = raw_data.loan_id
    user_id: int = raw_data.user_id
    loan_amount: str = raw_data.loan_amount
    purpose: str = raw_data.purpose
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))
    loan_applications_edited_record = query.first()

    if loan_applications_edited_record:
        for key, value in {
            "status": status,
            "loan_id": loan_id,
            "purpose": purpose,
            "user_id": user_id,
            "created_at": created_at,
            "loan_amount": loan_amount,
        }.items():
            setattr(loan_applications_edited_record, key, value)

        db.commit()
        db.refresh(loan_applications_edited_record)

        loan_applications_edited_record = (
            loan_applications_edited_record.to_dict()
            if hasattr(loan_applications_edited_record, "to_dict")
            else vars(loan_applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_edited_record": "loan_applications_edited_record"},
    }
    return res


async def delete_loan_applications_loan_id(db: Session, loan_id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_applications_deleted = record_to_delete.to_dict()
    else:
        loan_applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_deleted": "loan_applications_deleted"},
    }
    return res


async def get_role(db: Session):

    query = db.query(models.Role)

    role_all = query.all()
    role_all = [new_data.to_dict() for new_data in role_all] if role_all else role_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_all": "role_all"},
    }
    return res


async def get_role_id(db: Session, id: int):

    query = db.query(models.Role)
    query = query.filter(and_(models.Role.id == id))

    role_one = query.first()

    role_one = (
        (role_one.to_dict() if hasattr(role_one, "to_dict") else vars(role_one))
        if role_one
        else role_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_one": "role_one"},
    }
    return res


async def post_role(db: Session, raw_data: schemas.PostRole):
    id: str = raw_data.id
    name: str = raw_data.name
    alias: str = raw_data.alias
    description: str = raw_data.description
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "name": name,
        "alias": alias,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_role = models.Role(**record_to_be_added)
    db.add(new_role)
    db.commit()
    db.refresh(new_role)
    role_inserted_record = new_role.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_inserted_record": "role_inserted_record"},
    }
    return res


async def put_role_id(db: Session, raw_data: schemas.PutRoleId):
    id: str = raw_data.id
    name: str = raw_data.name
    alias: str = raw_data.alias
    description: str = raw_data.description
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Role)
    query = query.filter(and_(models.Role.id == id))
    role_edited_record = query.first()

    if role_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "alias": alias,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(role_edited_record, key, value)

        db.commit()
        db.refresh(role_edited_record)

        role_edited_record = (
            role_edited_record.to_dict()
            if hasattr(role_edited_record, "to_dict")
            else vars(role_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_edited_record": "role_edited_record"},
    }
    return res


async def delete_role_id(db: Session, id: int):

    query = db.query(models.Role)
    query = query.filter(and_(models.Role.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        role_deleted = record_to_delete.to_dict()
    else:
        role_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_deleted": "role_deleted"},
    }
    return res


async def get_user(db: Session):

    query = db.query(models.User)

    user_all = query.all()
    user_all = [new_data.to_dict() for new_data in user_all] if user_all else user_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_all": "user_all"},
    }
    return res


async def get_user_id(db: Session, id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.id == id))

    user_one = query.first()

    user_one = (
        (user_one.to_dict() if hasattr(user_one, "to_dict") else vars(user_one))
        if user_one
        else user_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_one": "user_one"},
    }
    return res


async def post_user(db: Session, raw_data: schemas.PostUser):
    id: str = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    role_id: str = raw_data.role_id
    phone: str = raw_data.phone
    avatar: str = raw_data.avatar
    bio: str = raw_data.bio
    email_notifications: bool = raw_data.email_notifications
    push_notifications: bool = raw_data.push_notifications
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    last_login: datetime.datetime = raw_data.last_login
    reset_token: str = raw_data.reset_token
    reset_token_expiry: datetime.datetime = raw_data.reset_token_expiry
    is_active: bool = raw_data.is_active
    email_verified: bool = raw_data.email_verified
    email_verification_token: str = raw_data.email_verification_token
    email_verification_expiry: datetime.datetime = raw_data.email_verification_expiry

    record_to_be_added = {
        "id": id,
        "bio": bio,
        "name": name,
        "email": email,
        "phone": phone,
        "avatar": avatar,
        "role_id": role_id,
        "is_active": is_active,
        "created_at": created_at,
        "last_login": last_login,
        "updated_at": updated_at,
        "reset_token": reset_token,
        "password_hash": password_hash,
        "email_verified": email_verified,
        "push_notifications": push_notifications,
        "reset_token_expiry": reset_token_expiry,
        "email_notifications": email_notifications,
        "email_verification_token": email_verification_token,
        "email_verification_expiry": email_verification_expiry,
    }
    new_user = models.User(**record_to_be_added)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    user_inserted_record = new_user.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_inserted_record": "user_inserted_record"},
    }
    return res


async def put_user_id(db: Session, raw_data: schemas.PutUserId):
    id: str = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    role_id: str = raw_data.role_id
    phone: str = raw_data.phone
    avatar: str = raw_data.avatar
    bio: str = raw_data.bio
    email_notifications: bool = raw_data.email_notifications
    push_notifications: bool = raw_data.push_notifications
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    last_login: datetime.datetime = raw_data.last_login
    reset_token: str = raw_data.reset_token
    reset_token_expiry: datetime.datetime = raw_data.reset_token_expiry
    is_active: bool = raw_data.is_active
    email_verified: bool = raw_data.email_verified
    email_verification_token: str = raw_data.email_verification_token
    email_verification_expiry: datetime.datetime = raw_data.email_verification_expiry

    query = db.query(models.User)
    query = query.filter(and_(models.User.id == id))
    user_edited_record = query.first()

    if user_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "name": name,
            "email": email,
            "phone": phone,
            "avatar": avatar,
            "role_id": role_id,
            "is_active": is_active,
            "created_at": created_at,
            "last_login": last_login,
            "updated_at": updated_at,
            "reset_token": reset_token,
            "password_hash": password_hash,
            "email_verified": email_verified,
            "push_notifications": push_notifications,
            "reset_token_expiry": reset_token_expiry,
            "email_notifications": email_notifications,
            "email_verification_token": email_verification_token,
            "email_verification_expiry": email_verification_expiry,
        }.items():
            setattr(user_edited_record, key, value)

        db.commit()
        db.refresh(user_edited_record)

        user_edited_record = (
            user_edited_record.to_dict()
            if hasattr(user_edited_record, "to_dict")
            else vars(user_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_edited_record": "user_edited_record"},
    }
    return res


async def delete_user_id(db: Session, id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_deleted = record_to_delete.to_dict()
    else:
        user_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_deleted": "user_deleted"},
    }
    return res


async def get_user_permission(db: Session):

    query = db.query(models.UserPermission)

    user_permission_all = query.all()
    user_permission_all = (
        [new_data.to_dict() for new_data in user_permission_all]
        if user_permission_all
        else user_permission_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_permission_all": "user_permission_all"},
    }
    return res


async def get_user_permission_id(db: Session, id: int):

    query = db.query(models.UserPermission)
    query = query.filter(and_(models.UserPermission.id == id))

    user_permission_one = query.first()

    user_permission_one = (
        (
            user_permission_one.to_dict()
            if hasattr(user_permission_one, "to_dict")
            else vars(user_permission_one)
        )
        if user_permission_one
        else user_permission_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_permission_one": "user_permission_one"},
    }
    return res


async def post_user_permission(db: Session, raw_data: schemas.PostUserPermission):
    id: str = raw_data.id
    user_id: str = raw_data.user_id
    permission_id: str = raw_data.permission_id
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "created_at": created_at,
        "permission_id": permission_id,
    }
    new_user_permission = models.UserPermission(**record_to_be_added)
    db.add(new_user_permission)
    db.commit()
    db.refresh(new_user_permission)
    user_permission_inserted_record = new_user_permission.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_permission_inserted_record": "user_permission_inserted_record"},
    }
    return res


async def put_user_permission_id(db: Session, raw_data: schemas.PutUserPermissionId):
    id: str = raw_data.id
    user_id: str = raw_data.user_id
    permission_id: str = raw_data.permission_id
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.UserPermission)
    query = query.filter(and_(models.UserPermission.id == id))
    user_permission_edited_record = query.first()

    if user_permission_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at": created_at,
            "permission_id": permission_id,
        }.items():
            setattr(user_permission_edited_record, key, value)

        db.commit()
        db.refresh(user_permission_edited_record)

        user_permission_edited_record = (
            user_permission_edited_record.to_dict()
            if hasattr(user_permission_edited_record, "to_dict")
            else vars(user_permission_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_permission_edited_record": "user_permission_edited_record"},
    }
    return res


async def delete_api_key_id(db: Session, id: int):

    query = db.query(models.ApiKey)
    query = query.filter(and_(models.ApiKey.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        api_key_deleted = record_to_delete.to_dict()
    else:
        api_key_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_key_deleted": "api_key_deleted"},
    }
    return res


async def delete_user_permission_id(db: Session, id: int):

    query = db.query(models.UserPermission)
    query = query.filter(and_(models.UserPermission.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_permission_deleted = record_to_delete.to_dict()
    else:
        user_permission_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_permission_deleted": "user_permission_deleted"},
    }
    return res


async def get_permission(db: Session):

    query = db.query(models.Permission)

    permission_all = query.all()
    permission_all = (
        [new_data.to_dict() for new_data in permission_all]
        if permission_all
        else permission_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permission_all": "permission_all"},
    }
    return res


async def get_permission_id(db: Session, id: int):

    query = db.query(models.Permission)
    query = query.filter(and_(models.Permission.id == id))

    permission_one = query.first()

    permission_one = (
        (
            permission_one.to_dict()
            if hasattr(permission_one, "to_dict")
            else vars(permission_one)
        )
        if permission_one
        else permission_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permission_one": "permission_one"},
    }
    return res


async def post_permission(db: Session, raw_data: schemas.PostPermission):
    id: str = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    resource: str = raw_data.resource
    action: str = raw_data.action
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "name": name,
        "action": action,
        "resource": resource,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_permission = models.Permission(**record_to_be_added)
    db.add(new_permission)
    db.commit()
    db.refresh(new_permission)
    permission_inserted_record = new_permission.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permission_inserted_record": "permission_inserted_record"},
    }
    return res


async def put_permission_id(db: Session, raw_data: schemas.PutPermissionId):
    id: str = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    resource: str = raw_data.resource
    action: str = raw_data.action
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Permission)
    query = query.filter(and_(models.Permission.id == id))
    permission_edited_record = query.first()

    if permission_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "action": action,
            "resource": resource,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(permission_edited_record, key, value)

        db.commit()
        db.refresh(permission_edited_record)

        permission_edited_record = (
            permission_edited_record.to_dict()
            if hasattr(permission_edited_record, "to_dict")
            else vars(permission_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permission_edited_record": "permission_edited_record"},
    }
    return res


async def delete_permission_id(db: Session, id: int):

    query = db.query(models.Permission)
    query = query.filter(and_(models.Permission.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        permission_deleted = record_to_delete.to_dict()
    else:
        permission_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permission_deleted": "permission_deleted"},
    }
    return res


async def get_role_permission(db: Session):

    query = db.query(models.RolePermission)

    role_permission_all = query.all()
    role_permission_all = (
        [new_data.to_dict() for new_data in role_permission_all]
        if role_permission_all
        else role_permission_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permission_all": "role_permission_all"},
    }
    return res


async def get_role_permission_id(db: Session, id: int):

    query = db.query(models.RolePermission)
    query = query.filter(and_(models.RolePermission.id == id))

    role_permission_one = query.first()

    role_permission_one = (
        (
            role_permission_one.to_dict()
            if hasattr(role_permission_one, "to_dict")
            else vars(role_permission_one)
        )
        if role_permission_one
        else role_permission_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permission_one": "role_permission_one"},
    }
    return res


async def post_role_permission(db: Session, raw_data: schemas.PostRolePermission):
    id: str = raw_data.id
    role_id: str = raw_data.role_id
    permission_id: str = raw_data.permission_id
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "id": id,
        "role_id": role_id,
        "created_at": created_at,
        "permission_id": permission_id,
    }
    new_role_permission = models.RolePermission(**record_to_be_added)
    db.add(new_role_permission)
    db.commit()
    db.refresh(new_role_permission)
    role_permission_inserted_record = new_role_permission.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permission_inserted_record": "role_permission_inserted_record"},
    }
    return res


async def put_role_permission_id(db: Session, raw_data: schemas.PutRolePermissionId):
    id: str = raw_data.id
    role_id: str = raw_data.role_id
    permission_id: str = raw_data.permission_id
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.RolePermission)
    query = query.filter(and_(models.RolePermission.id == id))
    role_permission_edited_record = query.first()

    if role_permission_edited_record:
        for key, value in {
            "id": id,
            "role_id": role_id,
            "created_at": created_at,
            "permission_id": permission_id,
        }.items():
            setattr(role_permission_edited_record, key, value)

        db.commit()
        db.refresh(role_permission_edited_record)

        role_permission_edited_record = (
            role_permission_edited_record.to_dict()
            if hasattr(role_permission_edited_record, "to_dict")
            else vars(role_permission_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permission_edited_record": "role_permission_edited_record"},
    }
    return res


async def delete_role_permission_id(db: Session, id: int):

    query = db.query(models.RolePermission)
    query = query.filter(and_(models.RolePermission.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        role_permission_deleted = record_to_delete.to_dict()
    else:
        role_permission_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permission_deleted": "role_permission_deleted"},
    }
    return res


async def get_api_key(db: Session):

    query = db.query(models.ApiKey)

    api_key_all = query.all()
    api_key_all = (
        [new_data.to_dict() for new_data in api_key_all] if api_key_all else api_key_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_key_all": "api_key_all"},
    }
    return res


async def get_api_key_id(db: Session, id: int):

    query = db.query(models.ApiKey)
    query = query.filter(and_(models.ApiKey.id == id))

    api_key_one = query.first()

    api_key_one = (
        (
            api_key_one.to_dict()
            if hasattr(api_key_one, "to_dict")
            else vars(api_key_one)
        )
        if api_key_one
        else api_key_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_key_one": "api_key_one"},
    }
    return res


async def post_api_key(db: Session, raw_data: schemas.PostApiKey):
    id: str = raw_data.id
    name: str = raw_data.name
    key: str = raw_data.key
    description: str = raw_data.description
    permissions: dict = raw_data.permissions
    is_active: bool = raw_data.is_active
    expires_at: datetime.datetime = raw_data.expires_at
    last_used: datetime.datetime = raw_data.last_used
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    created_by: str = raw_data.created_by

    record_to_be_added = {
        "id": id,
        "key": key,
        "name": name,
        "is_active": is_active,
        "last_used": last_used,
        "created_at": created_at,
        "created_by": created_by,
        "expires_at": expires_at,
        "updated_at": updated_at,
        "description": description,
        "permissions": permissions,
    }
    new_api_key = models.ApiKey(**record_to_be_added)
    db.add(new_api_key)
    db.commit()
    db.refresh(new_api_key)
    api_key_inserted_record = new_api_key.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_key_inserted_record": "api_key_inserted_record"},
    }
    return res


async def put_api_key_id(db: Session, raw_data: schemas.PutApiKeyId):
    id: str = raw_data.id
    name: str = raw_data.name
    key: str = raw_data.key
    description: str = raw_data.description
    permissions: dict = raw_data.permissions
    is_active: bool = raw_data.is_active
    expires_at: datetime.datetime = raw_data.expires_at
    last_used: datetime.datetime = raw_data.last_used
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    created_by: str = raw_data.created_by

    query = db.query(models.ApiKey)
    query = query.filter(and_(models.ApiKey.id == id))
    api_key_edited_record = query.first()

    if api_key_edited_record:
        for key, value in {
            "id": id,
            "key": key,
            "name": name,
            "is_active": is_active,
            "last_used": last_used,
            "created_at": created_at,
            "created_by": created_by,
            "expires_at": expires_at,
            "updated_at": updated_at,
            "description": description,
            "permissions": permissions,
        }.items():
            setattr(api_key_edited_record, key, value)

        db.commit()
        db.refresh(api_key_edited_record)

        api_key_edited_record = (
            api_key_edited_record.to_dict()
            if hasattr(api_key_edited_record, "to_dict")
            else vars(api_key_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_key_edited_record": "api_key_edited_record"},
    }
    return res


async def get_customer(db: Session):

    query = db.query(models.Customer)

    customer_all = query.all()
    customer_all = (
        [new_data.to_dict() for new_data in customer_all]
        if customer_all
        else customer_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_all": "customer_all"},
    }
    return res


async def get_customer_id(db: Session, id: int):

    query = db.query(models.Customer)
    query = query.filter(and_(models.Customer.id == id))

    customer_one = query.first()

    customer_one = (
        (
            customer_one.to_dict()
            if hasattr(customer_one, "to_dict")
            else vars(customer_one)
        )
        if customer_one
        else customer_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_one": "customer_one"},
    }
    return res


async def post_customer(db: Session, raw_data: schemas.PostCustomer):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    mobile: str = raw_data.mobile
    email: str = raw_data.email
    first_name: str = raw_data.first_name
    middle_name: str = raw_data.middle_name
    last_name: str = raw_data.last_name
    father_fname: str = raw_data.father_fname
    father_mname: str = raw_data.father_mname
    father_lname: str = raw_data.father_lname
    mother_fname: str = raw_data.mother_fname
    mother_mname: str = raw_data.mother_mname
    mother_lname: str = raw_data.mother_lname
    is_mobile_number_verified: bool = raw_data.is_mobile_number_verified
    is_email_verified: bool = raw_data.is_email_verified
    gender: str = raw_data.gender
    pan: str = raw_data.pan
    profession_type: str = raw_data.profession_type
    marital_status: str = raw_data.marital_status
    designation: str = raw_data.designation
    sp_mobile_number: str = raw_data.sp_mobile_number
    password_hash: str = raw_data.password_hash
    google_id: str = raw_data.google_id
    facebook_id: str = raw_data.facebook_id
    source_from: str = raw_data.source_from
    utm_source: str = raw_data.utm_source
    utm_medium: str = raw_data.utm_medium
    utm_campaign: str = raw_data.utm_campaign
    utm_channel: str = raw_data.utm_channel
    ad_group_id: str = raw_data.ad_group_id
    campaign_id: str = raw_data.campaign_id
    utm_term: str = raw_data.utm_term
    ad: str = raw_data.ad
    mt: str = raw_data.mt
    adpos: str = raw_data.adpos
    gad: str = raw_data.gad
    gclid: str = raw_data.gclid
    device_type: str = raw_data.device_type
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "ad": ad,
        "id": id,
        "mt": mt,
        "gad": gad,
        "pan": pan,
        "adpos": adpos,
        "email": email,
        "gclid": gclid,
        "gender": gender,
        "mobile": mobile,
        "utm_term": utm_term,
        "google_id": google_id,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "utm_medium": utm_medium,
        "utm_source": utm_source,
        "ad_group_id": ad_group_id,
        "campaign_id": campaign_id,
        "customer_id": customer_id,
        "designation": designation,
        "device_type": device_type,
        "facebook_id": facebook_id,
        "middle_name": middle_name,
        "source_from": source_from,
        "utm_channel": utm_channel,
        "father_fname": father_fname,
        "father_lname": father_lname,
        "father_mname": father_mname,
        "mother_fname": mother_fname,
        "mother_lname": mother_lname,
        "mother_mname": mother_mname,
        "utm_campaign": utm_campaign,
        "password_hash": password_hash,
        "marital_status": marital_status,
        "profession_type": profession_type,
        "sp_mobile_number": sp_mobile_number,
        "is_email_verified": is_email_verified,
        "is_mobile_number_verified": is_mobile_number_verified,
    }
    new_customer = models.Customer(**record_to_be_added)
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    customer_inserted_record = new_customer.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_inserted_record": "customer_inserted_record"},
    }
    return res


async def put_customer_id(db: Session, raw_data: schemas.PutCustomerId):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    mobile: str = raw_data.mobile
    email: str = raw_data.email
    first_name: str = raw_data.first_name
    middle_name: str = raw_data.middle_name
    last_name: str = raw_data.last_name
    father_fname: str = raw_data.father_fname
    father_mname: str = raw_data.father_mname
    father_lname: str = raw_data.father_lname
    mother_fname: str = raw_data.mother_fname
    mother_mname: str = raw_data.mother_mname
    mother_lname: str = raw_data.mother_lname
    is_mobile_number_verified: bool = raw_data.is_mobile_number_verified
    is_email_verified: bool = raw_data.is_email_verified
    gender: str = raw_data.gender
    pan: str = raw_data.pan
    profession_type: str = raw_data.profession_type
    marital_status: str = raw_data.marital_status
    designation: str = raw_data.designation
    sp_mobile_number: str = raw_data.sp_mobile_number
    password_hash: str = raw_data.password_hash
    google_id: str = raw_data.google_id
    facebook_id: str = raw_data.facebook_id
    source_from: str = raw_data.source_from
    utm_source: str = raw_data.utm_source
    utm_medium: str = raw_data.utm_medium
    utm_campaign: str = raw_data.utm_campaign
    utm_channel: str = raw_data.utm_channel
    ad_group_id: str = raw_data.ad_group_id
    campaign_id: str = raw_data.campaign_id
    utm_term: str = raw_data.utm_term
    ad: str = raw_data.ad
    mt: str = raw_data.mt
    adpos: str = raw_data.adpos
    gad: str = raw_data.gad
    gclid: str = raw_data.gclid
    device_type: str = raw_data.device_type
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Customer)
    query = query.filter(and_(models.Customer.id == id))
    customer_edited_record = query.first()

    if customer_edited_record:
        for key, value in {
            "ad": ad,
            "id": id,
            "mt": mt,
            "gad": gad,
            "pan": pan,
            "adpos": adpos,
            "email": email,
            "gclid": gclid,
            "gender": gender,
            "mobile": mobile,
            "utm_term": utm_term,
            "google_id": google_id,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "utm_medium": utm_medium,
            "utm_source": utm_source,
            "ad_group_id": ad_group_id,
            "campaign_id": campaign_id,
            "customer_id": customer_id,
            "designation": designation,
            "device_type": device_type,
            "facebook_id": facebook_id,
            "middle_name": middle_name,
            "source_from": source_from,
            "utm_channel": utm_channel,
            "father_fname": father_fname,
            "father_lname": father_lname,
            "father_mname": father_mname,
            "mother_fname": mother_fname,
            "mother_lname": mother_lname,
            "mother_mname": mother_mname,
            "utm_campaign": utm_campaign,
            "password_hash": password_hash,
            "marital_status": marital_status,
            "profession_type": profession_type,
            "sp_mobile_number": sp_mobile_number,
            "is_email_verified": is_email_verified,
            "is_mobile_number_verified": is_mobile_number_verified,
        }.items():
            setattr(customer_edited_record, key, value)

        db.commit()
        db.refresh(customer_edited_record)

        customer_edited_record = (
            customer_edited_record.to_dict()
            if hasattr(customer_edited_record, "to_dict")
            else vars(customer_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_edited_record": "customer_edited_record"},
    }
    return res


async def delete_customer_id(db: Session, id: int):

    query = db.query(models.Customer)
    query = query.filter(and_(models.Customer.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_deleted = record_to_delete.to_dict()
    else:
        customer_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_deleted": "customer_deleted"},
    }
    return res


async def get_customer_meta(db: Session):

    query = db.query(models.CustomerMeta)

    customer_meta_all = query.all()
    customer_meta_all = (
        [new_data.to_dict() for new_data in customer_meta_all]
        if customer_meta_all
        else customer_meta_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_meta_all": "customer_meta_all"},
    }
    return res


async def get_customer_address(db: Session):

    query = db.query(models.CustomerAddress)

    customer_address_all = query.all()
    customer_address_all = (
        [new_data.to_dict() for new_data in customer_address_all]
        if customer_address_all
        else customer_address_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_address_all": "customer_address_all"},
    }
    return res


async def get_customer_meta_id(db: Session, id: int):

    query = db.query(models.CustomerMeta)
    query = query.filter(and_(models.CustomerMeta.id == id))

    customer_meta_one = query.first()

    customer_meta_one = (
        (
            customer_meta_one.to_dict()
            if hasattr(customer_meta_one, "to_dict")
            else vars(customer_meta_one)
        )
        if customer_meta_one
        else customer_meta_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_meta_one": "customer_meta_one"},
    }
    return res


async def post_customer_meta(db: Session, raw_data: schemas.PostCustomerMeta):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    secondary_mobile: str = raw_data.secondary_mobile
    secondary_email: str = raw_data.secondary_email
    spouse_name: str = raw_data.spouse_name
    expected_retirement_age: int = raw_data.expected_retirement_age
    no_of_earning_members: int = raw_data.no_of_earning_members
    no_of_family_members: int = raw_data.no_of_family_members
    email_consent: bool = raw_data.email_consent
    notification_consent: bool = raw_data.notification_consent
    whatsapp_consent: bool = raw_data.whatsapp_consent
    sms_consent: bool = raw_data.sms_consent
    profile_picture: str = raw_data.profile_picture
    firebase_token: str = raw_data.firebase_token
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "created_at": created_at,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "sms_consent": sms_consent,
        "spouse_name": spouse_name,
        "email_consent": email_consent,
        "firebase_token": firebase_token,
        "profile_picture": profile_picture,
        "secondary_email": secondary_email,
        "secondary_mobile": secondary_mobile,
        "whatsapp_consent": whatsapp_consent,
        "no_of_family_members": no_of_family_members,
        "notification_consent": notification_consent,
        "no_of_earning_members": no_of_earning_members,
        "expected_retirement_age": expected_retirement_age,
    }
    new_customer_meta = models.CustomerMeta(**record_to_be_added)
    db.add(new_customer_meta)
    db.commit()
    db.refresh(new_customer_meta)
    customer_meta_inserted_record = new_customer_meta.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_meta_inserted_record": "customer_meta_inserted_record"},
    }
    return res


async def put_customer_meta_id(db: Session, raw_data: schemas.PutCustomerMetaId):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    secondary_mobile: str = raw_data.secondary_mobile
    secondary_email: str = raw_data.secondary_email
    spouse_name: str = raw_data.spouse_name
    expected_retirement_age: int = raw_data.expected_retirement_age
    no_of_earning_members: int = raw_data.no_of_earning_members
    no_of_family_members: int = raw_data.no_of_family_members
    email_consent: bool = raw_data.email_consent
    notification_consent: bool = raw_data.notification_consent
    whatsapp_consent: bool = raw_data.whatsapp_consent
    sms_consent: bool = raw_data.sms_consent
    profile_picture: str = raw_data.profile_picture
    firebase_token: str = raw_data.firebase_token
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.CustomerMeta)
    query = query.filter(and_(models.CustomerMeta.id == id))
    customer_meta_edited_record = query.first()

    if customer_meta_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "sms_consent": sms_consent,
            "spouse_name": spouse_name,
            "email_consent": email_consent,
            "firebase_token": firebase_token,
            "profile_picture": profile_picture,
            "secondary_email": secondary_email,
            "secondary_mobile": secondary_mobile,
            "whatsapp_consent": whatsapp_consent,
            "no_of_family_members": no_of_family_members,
            "notification_consent": notification_consent,
            "no_of_earning_members": no_of_earning_members,
            "expected_retirement_age": expected_retirement_age,
        }.items():
            setattr(customer_meta_edited_record, key, value)

        db.commit()
        db.refresh(customer_meta_edited_record)

        customer_meta_edited_record = (
            customer_meta_edited_record.to_dict()
            if hasattr(customer_meta_edited_record, "to_dict")
            else vars(customer_meta_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_meta_edited_record": "customer_meta_edited_record"},
    }
    return res


async def delete_customer_meta_id(db: Session, id: int):

    query = db.query(models.CustomerMeta)
    query = query.filter(and_(models.CustomerMeta.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_meta_deleted = record_to_delete.to_dict()
    else:
        customer_meta_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_meta_deleted": "customer_meta_deleted"},
    }
    return res


async def get_customer_address_id(db: Session, id: int):

    query = db.query(models.CustomerAddress)
    query = query.filter(and_(models.CustomerAddress.id == id))

    customer_address_one = query.first()

    customer_address_one = (
        (
            customer_address_one.to_dict()
            if hasattr(customer_address_one, "to_dict")
            else vars(customer_address_one)
        )
        if customer_address_one
        else customer_address_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_address_one": "customer_address_one"},
    }
    return res


async def post_customer_address(db: Session, raw_data: schemas.PostCustomerAddress):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    address_type: str = raw_data.address_type
    address_line_1: str = raw_data.address_line_1
    address_line_2: str = raw_data.address_line_2
    address_line_3: str = raw_data.address_line_3
    pin_code: str = raw_data.pin_code
    city: str = raw_data.city
    state: str = raw_data.state
    country: str = raw_data.country
    landmark: str = raw_data.landmark
    property_status: str = raw_data.property_status
    property_value: float = raw_data.property_value
    property_type: str = raw_data.property_type
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "city": city,
        "state": state,
        "country": country,
        "landmark": landmark,
        "pin_code": pin_code,
        "created_at": created_at,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "address_type": address_type,
        "property_type": property_type,
        "address_line_1": address_line_1,
        "address_line_2": address_line_2,
        "address_line_3": address_line_3,
        "property_value": property_value,
        "property_status": property_status,
    }
    new_customer_address = models.CustomerAddress(**record_to_be_added)
    db.add(new_customer_address)
    db.commit()
    db.refresh(new_customer_address)
    customer_address_inserted_record = new_customer_address.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_address_inserted_record": "customer_address_inserted_record"
        },
    }
    return res


async def put_customer_address_id(db: Session, raw_data: schemas.PutCustomerAddressId):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    address_type: str = raw_data.address_type
    address_line_1: str = raw_data.address_line_1
    address_line_2: str = raw_data.address_line_2
    address_line_3: str = raw_data.address_line_3
    pin_code: str = raw_data.pin_code
    city: str = raw_data.city
    state: str = raw_data.state
    country: str = raw_data.country
    landmark: str = raw_data.landmark
    property_status: str = raw_data.property_status
    property_value: float = raw_data.property_value
    property_type: str = raw_data.property_type
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.CustomerAddress)
    query = query.filter(and_(models.CustomerAddress.id == id))
    customer_address_edited_record = query.first()

    if customer_address_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "state": state,
            "country": country,
            "landmark": landmark,
            "pin_code": pin_code,
            "created_at": created_at,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "address_type": address_type,
            "property_type": property_type,
            "address_line_1": address_line_1,
            "address_line_2": address_line_2,
            "address_line_3": address_line_3,
            "property_value": property_value,
            "property_status": property_status,
        }.items():
            setattr(customer_address_edited_record, key, value)

        db.commit()
        db.refresh(customer_address_edited_record)

        customer_address_edited_record = (
            customer_address_edited_record.to_dict()
            if hasattr(customer_address_edited_record, "to_dict")
            else vars(customer_address_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_address_edited_record": "customer_address_edited_record"},
    }
    return res


async def delete_customer_address_id(db: Session, id: int):

    query = db.query(models.CustomerAddress)
    query = query.filter(and_(models.CustomerAddress.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_address_deleted = record_to_delete.to_dict()
    else:
        customer_address_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_address_deleted": "customer_address_deleted"},
    }
    return res


async def get_customer_company(db: Session):

    query = db.query(models.CustomerCompany)

    customer_company_all = query.all()
    customer_company_all = (
        [new_data.to_dict() for new_data in customer_company_all]
        if customer_company_all
        else customer_company_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_company_all": "customer_company_all"},
    }
    return res


async def get_customer_company_id(db: Session, id: int):

    query = db.query(models.CustomerCompany)
    query = query.filter(and_(models.CustomerCompany.id == id))

    customer_company_one = query.first()

    customer_company_one = (
        (
            customer_company_one.to_dict()
            if hasattr(customer_company_one, "to_dict")
            else vars(customer_company_one)
        )
        if customer_company_one
        else customer_company_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_company_one": "customer_company_one"},
    }
    return res


async def post_customer_company(db: Session, raw_data: schemas.PostCustomerCompany):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    income_type: str = raw_data.income_type
    employee_type: str = raw_data.employee_type
    monthly_income: float = raw_data.monthly_income
    employment_start_date: datetime.datetime = raw_data.employment_start_date
    employment_end_date: datetime.datetime = raw_data.employment_end_date
    profession: str = raw_data.profession
    income_mode: str = raw_data.income_mode
    business_vintage: str = raw_data.business_vintage
    business_turnover: float = raw_data.business_turnover
    total_work_exp: str = raw_data.total_work_exp
    nature_of_business: str = raw_data.nature_of_business
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "created_at": created_at,
        "profession": profession,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "income_mode": income_mode,
        "income_type": income_type,
        "employee_type": employee_type,
        "monthly_income": monthly_income,
        "total_work_exp": total_work_exp,
        "business_vintage": business_vintage,
        "business_turnover": business_turnover,
        "nature_of_business": nature_of_business,
        "employment_end_date": employment_end_date,
        "employment_start_date": employment_start_date,
    }
    new_customer_company = models.CustomerCompany(**record_to_be_added)
    db.add(new_customer_company)
    db.commit()
    db.refresh(new_customer_company)
    customer_company_inserted_record = new_customer_company.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_company_inserted_record": "customer_company_inserted_record"
        },
    }
    return res


async def put_customer_company_id(db: Session, raw_data: schemas.PutCustomerCompanyId):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    income_type: str = raw_data.income_type
    employee_type: str = raw_data.employee_type
    monthly_income: float = raw_data.monthly_income
    employment_start_date: datetime.datetime = raw_data.employment_start_date
    employment_end_date: datetime.datetime = raw_data.employment_end_date
    profession: str = raw_data.profession
    income_mode: str = raw_data.income_mode
    business_vintage: str = raw_data.business_vintage
    business_turnover: float = raw_data.business_turnover
    total_work_exp: str = raw_data.total_work_exp
    nature_of_business: str = raw_data.nature_of_business
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.CustomerCompany)
    query = query.filter(and_(models.CustomerCompany.id == id))
    customer_company_edited_record = query.first()

    if customer_company_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "profession": profession,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "income_mode": income_mode,
            "income_type": income_type,
            "employee_type": employee_type,
            "monthly_income": monthly_income,
            "total_work_exp": total_work_exp,
            "business_vintage": business_vintage,
            "business_turnover": business_turnover,
            "nature_of_business": nature_of_business,
            "employment_end_date": employment_end_date,
            "employment_start_date": employment_start_date,
        }.items():
            setattr(customer_company_edited_record, key, value)

        db.commit()
        db.refresh(customer_company_edited_record)

        customer_company_edited_record = (
            customer_company_edited_record.to_dict()
            if hasattr(customer_company_edited_record, "to_dict")
            else vars(customer_company_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_company_edited_record": "customer_company_edited_record"},
    }
    return res


async def delete_customer_company_id(db: Session, id: int):

    query = db.query(models.CustomerCompany)
    query = query.filter(and_(models.CustomerCompany.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_company_deleted = record_to_delete.to_dict()
    else:
        customer_company_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_company_deleted": "customer_company_deleted"},
    }
    return res


async def get_customer_income(db: Session):

    query = db.query(models.CustomerIncome)

    customer_income_all = query.all()
    customer_income_all = (
        [new_data.to_dict() for new_data in customer_income_all]
        if customer_income_all
        else customer_income_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_income_all": "customer_income_all"},
    }
    return res


async def get_customer_income_id(db: Session, id: int):

    query = db.query(models.CustomerIncome)
    query = query.filter(and_(models.CustomerIncome.id == id))

    customer_income_one = query.first()

    customer_income_one = (
        (
            customer_income_one.to_dict()
            if hasattr(customer_income_one, "to_dict")
            else vars(customer_income_one)
        )
        if customer_income_one
        else customer_income_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_income_one": "customer_income_one"},
    }
    return res


async def post_customer_income(db: Session, raw_data: schemas.PostCustomerIncome):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    customer_company_id: str = raw_data.customer_company_id
    income_type: str = raw_data.income_type
    employee_type: str = raw_data.employee_type
    monthly_income: float = raw_data.monthly_income
    employment_start_date: datetime.datetime = raw_data.employment_start_date
    employment_end_date: datetime.datetime = raw_data.employment_end_date
    profession: str = raw_data.profession
    income_mode: str = raw_data.income_mode
    business_vintage: str = raw_data.business_vintage
    business_turnover: float = raw_data.business_turnover
    total_work_exp: str = raw_data.total_work_exp
    nature_of_business: str = raw_data.nature_of_business
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "created_at": created_at,
        "profession": profession,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "income_mode": income_mode,
        "income_type": income_type,
        "employee_type": employee_type,
        "monthly_income": monthly_income,
        "total_work_exp": total_work_exp,
        "business_vintage": business_vintage,
        "business_turnover": business_turnover,
        "nature_of_business": nature_of_business,
        "customer_company_id": customer_company_id,
        "employment_end_date": employment_end_date,
        "employment_start_date": employment_start_date,
    }
    new_customer_income = models.CustomerIncome(**record_to_be_added)
    db.add(new_customer_income)
    db.commit()
    db.refresh(new_customer_income)
    customer_income_inserted_record = new_customer_income.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_income_inserted_record": "customer_income_inserted_record"},
    }
    return res


async def post_customer_bank_account(
    db: Session, raw_data: schemas.PostCustomerBankAccount
):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    bank_account_name: str = raw_data.bank_account_name
    account_number: str = raw_data.account_number
    ifsc: str = raw_data.ifsc
    account_type: str = raw_data.account_type
    branch: str = raw_data.branch
    branch_code: str = raw_data.branch_code
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "ifsc": ifsc,
        "branch": branch,
        "created_at": created_at,
        "updated_at": updated_at,
        "branch_code": branch_code,
        "customer_id": customer_id,
        "account_type": account_type,
        "account_number": account_number,
        "bank_account_name": bank_account_name,
    }
    new_customer_bank_account = models.CustomerBankAccount(**record_to_be_added)
    db.add(new_customer_bank_account)
    db.commit()
    db.refresh(new_customer_bank_account)
    customer_bank_account_inserted_record = new_customer_bank_account.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_bank_account_inserted_record": "customer_bank_account_inserted_record"
        },
    }
    return res


async def put_customer_income_id(db: Session, raw_data: schemas.PutCustomerIncomeId):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    customer_company_id: str = raw_data.customer_company_id
    income_type: str = raw_data.income_type
    employee_type: str = raw_data.employee_type
    monthly_income: float = raw_data.monthly_income
    employment_start_date: datetime.datetime = raw_data.employment_start_date
    employment_end_date: datetime.datetime = raw_data.employment_end_date
    profession: str = raw_data.profession
    income_mode: str = raw_data.income_mode
    business_vintage: str = raw_data.business_vintage
    business_turnover: float = raw_data.business_turnover
    total_work_exp: str = raw_data.total_work_exp
    nature_of_business: str = raw_data.nature_of_business
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.CustomerIncome)
    query = query.filter(and_(models.CustomerIncome.id == id))
    customer_income_edited_record = query.first()

    if customer_income_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "profession": profession,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "income_mode": income_mode,
            "income_type": income_type,
            "employee_type": employee_type,
            "monthly_income": monthly_income,
            "total_work_exp": total_work_exp,
            "business_vintage": business_vintage,
            "business_turnover": business_turnover,
            "nature_of_business": nature_of_business,
            "customer_company_id": customer_company_id,
            "employment_end_date": employment_end_date,
            "employment_start_date": employment_start_date,
        }.items():
            setattr(customer_income_edited_record, key, value)

        db.commit()
        db.refresh(customer_income_edited_record)

        customer_income_edited_record = (
            customer_income_edited_record.to_dict()
            if hasattr(customer_income_edited_record, "to_dict")
            else vars(customer_income_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_income_edited_record": "customer_income_edited_record"},
    }
    return res


async def delete_customer_income_id(db: Session, id: int):

    query = db.query(models.CustomerIncome)
    query = query.filter(and_(models.CustomerIncome.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_income_deleted = record_to_delete.to_dict()
    else:
        customer_income_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_income_deleted": "customer_income_deleted"},
    }
    return res


async def get_customer_bank_account(db: Session):

    query = db.query(models.CustomerBankAccount)

    customer_bank_account_all = query.all()
    customer_bank_account_all = (
        [new_data.to_dict() for new_data in customer_bank_account_all]
        if customer_bank_account_all
        else customer_bank_account_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_bank_account_all": "customer_bank_account_all"},
    }
    return res


async def get_customer_bank_account_id(db: Session, id: int):

    query = db.query(models.CustomerBankAccount)
    query = query.filter(and_(models.CustomerBankAccount.id == id))

    customer_bank_account_one = query.first()

    customer_bank_account_one = (
        (
            customer_bank_account_one.to_dict()
            if hasattr(customer_bank_account_one, "to_dict")
            else vars(customer_bank_account_one)
        )
        if customer_bank_account_one
        else customer_bank_account_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_bank_account_one": "customer_bank_account_one"},
    }
    return res


async def put_customer_bank_account_id(
    db: Session, raw_data: schemas.PutCustomerBankAccountId
):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    bank_account_name: str = raw_data.bank_account_name
    account_number: str = raw_data.account_number
    ifsc: str = raw_data.ifsc
    account_type: str = raw_data.account_type
    branch: str = raw_data.branch
    branch_code: str = raw_data.branch_code
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.CustomerBankAccount)
    query = query.filter(and_(models.CustomerBankAccount.id == id))
    customer_bank_account_edited_record = query.first()

    if customer_bank_account_edited_record:
        for key, value in {
            "id": id,
            "ifsc": ifsc,
            "branch": branch,
            "created_at": created_at,
            "updated_at": updated_at,
            "branch_code": branch_code,
            "customer_id": customer_id,
            "account_type": account_type,
            "account_number": account_number,
            "bank_account_name": bank_account_name,
        }.items():
            setattr(customer_bank_account_edited_record, key, value)

        db.commit()
        db.refresh(customer_bank_account_edited_record)

        customer_bank_account_edited_record = (
            customer_bank_account_edited_record.to_dict()
            if hasattr(customer_bank_account_edited_record, "to_dict")
            else vars(customer_bank_account_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_bank_account_edited_record": "customer_bank_account_edited_record"
        },
    }
    return res


async def delete_customer_bank_account_id(db: Session, id: int):

    query = db.query(models.CustomerBankAccount)
    query = query.filter(and_(models.CustomerBankAccount.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_bank_account_deleted = record_to_delete.to_dict()
    else:
        customer_bank_account_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_bank_account_deleted": "customer_bank_account_deleted"},
    }
    return res


async def get_call_log(db: Session):

    query = db.query(models.CallLog)

    call_log_all = query.all()
    call_log_all = (
        [new_data.to_dict() for new_data in call_log_all]
        if call_log_all
        else call_log_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"call_log_all": "call_log_all"},
    }
    return res


async def get_call_log_id(db: Session, id: int):

    query = db.query(models.CallLog)
    query = query.filter(and_(models.CallLog.id == id))

    call_log_one = query.first()

    call_log_one = (
        (
            call_log_one.to_dict()
            if hasattr(call_log_one, "to_dict")
            else vars(call_log_one)
        )
        if call_log_one
        else call_log_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"call_log_one": "call_log_one"},
    }
    return res


async def post_call_log(db: Session, raw_data: schemas.PostCallLog):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    user_type: str = raw_data.user_type
    application_type: str = raw_data.application_type
    user_id: str = raw_data.user_id
    call_status: str = raw_data.call_status
    remarks: str = raw_data.remarks
    call_id: str = raw_data.call_id
    caller_id: str = raw_data.caller_id
    disposition: str = raw_data.disposition
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    created_by: str = raw_data.created_by

    record_to_be_added = {
        "id": id,
        "call_id": call_id,
        "remarks": remarks,
        "user_id": user_id,
        "caller_id": caller_id,
        "user_type": user_type,
        "created_at": created_at,
        "created_by": created_by,
        "updated_at": updated_at,
        "call_status": call_status,
        "customer_id": customer_id,
        "disposition": disposition,
        "application_type": application_type,
    }
    new_call_log = models.CallLog(**record_to_be_added)
    db.add(new_call_log)
    db.commit()
    db.refresh(new_call_log)
    call_log_inserted_record = new_call_log.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"call_log_inserted_record": "call_log_inserted_record"},
    }
    return res


async def put_call_log_id(db: Session, raw_data: schemas.PutCallLogId):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    user_type: str = raw_data.user_type
    application_type: str = raw_data.application_type
    user_id: str = raw_data.user_id
    call_status: str = raw_data.call_status
    remarks: str = raw_data.remarks
    call_id: str = raw_data.call_id
    caller_id: str = raw_data.caller_id
    disposition: str = raw_data.disposition
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    created_by: str = raw_data.created_by

    query = db.query(models.CallLog)
    query = query.filter(and_(models.CallLog.id == id))
    call_log_edited_record = query.first()

    if call_log_edited_record:
        for key, value in {
            "id": id,
            "call_id": call_id,
            "remarks": remarks,
            "user_id": user_id,
            "caller_id": caller_id,
            "user_type": user_type,
            "created_at": created_at,
            "created_by": created_by,
            "updated_at": updated_at,
            "call_status": call_status,
            "customer_id": customer_id,
            "disposition": disposition,
            "application_type": application_type,
        }.items():
            setattr(call_log_edited_record, key, value)

        db.commit()
        db.refresh(call_log_edited_record)

        call_log_edited_record = (
            call_log_edited_record.to_dict()
            if hasattr(call_log_edited_record, "to_dict")
            else vars(call_log_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"call_log_edited_record": "call_log_edited_record"},
    }
    return res


async def delete_call_log_id(db: Session, id: int):

    query = db.query(models.CallLog)
    query = query.filter(and_(models.CallLog.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        call_log_deleted = record_to_delete.to_dict()
    else:
        call_log_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"call_log_deleted": "call_log_deleted"},
    }
    return res


async def get_customer_activity_log(db: Session):

    query = db.query(models.CustomerActivityLog)

    customer_activity_log_all = query.all()
    customer_activity_log_all = (
        [new_data.to_dict() for new_data in customer_activity_log_all]
        if customer_activity_log_all
        else customer_activity_log_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_activity_log_all": "customer_activity_log_all"},
    }
    return res


async def get_customer_activity_log_id(db: Session, id: int):

    query = db.query(models.CustomerActivityLog)
    query = query.filter(and_(models.CustomerActivityLog.id == id))

    customer_activity_log_one = query.first()

    customer_activity_log_one = (
        (
            customer_activity_log_one.to_dict()
            if hasattr(customer_activity_log_one, "to_dict")
            else vars(customer_activity_log_one)
        )
        if customer_activity_log_one
        else customer_activity_log_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_activity_log_one": "customer_activity_log_one"},
    }
    return res


async def post_customer_activity_log(
    db: Session, raw_data: schemas.PostCustomerActivityLog
):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    application_type: str = raw_data.application_type
    application_id: str = raw_data.application_id
    field: str = raw_data.field
    from_value: str = raw_data.from_value
    to_value: str = raw_data.to_value
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    updated_by: str = raw_data.updated_by

    record_to_be_added = {
        "id": id,
        "field": field,
        "to_value": to_value,
        "created_at": created_at,
        "from_value": from_value,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "customer_id": customer_id,
        "application_id": application_id,
        "application_type": application_type,
    }
    new_customer_activity_log = models.CustomerActivityLog(**record_to_be_added)
    db.add(new_customer_activity_log)
    db.commit()
    db.refresh(new_customer_activity_log)
    customer_activity_log_inserted_record = new_customer_activity_log.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_activity_log_inserted_record": "customer_activity_log_inserted_record"
        },
    }
    return res


async def put_customer_activity_log_id(
    db: Session, raw_data: schemas.PutCustomerActivityLogId
):
    id: str = raw_data.id
    customer_id: str = raw_data.customer_id
    application_type: str = raw_data.application_type
    application_id: str = raw_data.application_id
    field: str = raw_data.field
    from_value: str = raw_data.from_value
    to_value: str = raw_data.to_value
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    updated_by: str = raw_data.updated_by

    query = db.query(models.CustomerActivityLog)
    query = query.filter(and_(models.CustomerActivityLog.id == id))
    customer_activity_log_edited_record = query.first()

    if customer_activity_log_edited_record:
        for key, value in {
            "id": id,
            "field": field,
            "to_value": to_value,
            "created_at": created_at,
            "from_value": from_value,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "customer_id": customer_id,
            "application_id": application_id,
            "application_type": application_type,
        }.items():
            setattr(customer_activity_log_edited_record, key, value)

        db.commit()
        db.refresh(customer_activity_log_edited_record)

        customer_activity_log_edited_record = (
            customer_activity_log_edited_record.to_dict()
            if hasattr(customer_activity_log_edited_record, "to_dict")
            else vars(customer_activity_log_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_activity_log_edited_record": "customer_activity_log_edited_record"
        },
    }
    return res


async def delete_customer_activity_log_id(db: Session, id: int):

    query = db.query(models.CustomerActivityLog)
    query = query.filter(and_(models.CustomerActivityLog.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_activity_log_deleted = record_to_delete.to_dict()
    else:
        customer_activity_log_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_activity_log_deleted": "customer_activity_log_deleted"},
    }
    return res


async def get_customer_application(db: Session):

    query = db.query(models.CustomerApplication)

    customer_application_all = query.all()
    customer_application_all = (
        [new_data.to_dict() for new_data in customer_application_all]
        if customer_application_all
        else customer_application_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_application_all": "customer_application_all"},
    }
    return res


async def get_customer_application_id(db: Session, id: int):

    query = db.query(models.CustomerApplication)
    query = query.filter(and_(models.CustomerApplication.id == id))

    customer_application_one = query.first()

    customer_application_one = (
        (
            customer_application_one.to_dict()
            if hasattr(customer_application_one, "to_dict")
            else vars(customer_application_one)
        )
        if customer_application_one
        else customer_application_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_application_one": "customer_application_one"},
    }
    return res


async def post_customer_application(
    db: Session, raw_data: schemas.PostCustomerApplication
):
    id: str = raw_data.id
    application_id: str = raw_data.application_id
    external_id: str = raw_data.external_id
    dsa_id: str = raw_data.dsa_id
    customer_id: str = raw_data.customer_id
    product_id: str = raw_data.product_id
    address_id: str = raw_data.address_id
    income_id: str = raw_data.income_id
    applied_loan_amount: float = raw_data.applied_loan_amount
    approved_loan_amount: float = raw_data.approved_loan_amount
    disbursed_loan_amount: float = raw_data.disbursed_loan_amount
    loan_tenure: int = raw_data.loan_tenure
    stage: str = raw_data.stage
    sub_stage: str = raw_data.sub_stage
    status: str = raw_data.status
    claim_status: str = raw_data.claim_status
    sub_status: str = raw_data.sub_status
    status_description: str = raw_data.status_description
    loan_stage_name: str = raw_data.loan_stage_name
    consent_given_at: datetime.datetime = raw_data.consent_given_at
    application_submitted_at: datetime.datetime = raw_data.application_submitted_at
    bureau_ref_id: str = raw_data.bureau_ref_id
    integration_stage: str = raw_data.integration_stage
    customer_bank_id: str = raw_data.customer_bank_id
    coapplicant_id: str = raw_data.coapplicant_id
    is_claim_request_exists: bool = raw_data.is_claim_request_exists
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    loan_apac_ref_los_number: str = raw_data.loan_apac_ref_los_number
    loan_reference_id: str = raw_data.loan_reference_id
    provisional_letter: str = raw_data.provisional_letter
    ventile_score: str = raw_data.ventile_score

    record_to_be_added = {
        "id": id,
        "stage": stage,
        "dsa_id": dsa_id,
        "status": status,
        "income_id": income_id,
        "sub_stage": sub_stage,
        "address_id": address_id,
        "created_at": created_at,
        "product_id": product_id,
        "sub_status": sub_status,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "external_id": external_id,
        "loan_tenure": loan_tenure,
        "claim_status": claim_status,
        "bureau_ref_id": bureau_ref_id,
        "ventile_score": ventile_score,
        "application_id": application_id,
        "coapplicant_id": coapplicant_id,
        "loan_stage_name": loan_stage_name,
        "consent_given_at": consent_given_at,
        "customer_bank_id": customer_bank_id,
        "integration_stage": integration_stage,
        "loan_reference_id": loan_reference_id,
        "provisional_letter": provisional_letter,
        "status_description": status_description,
        "applied_loan_amount": applied_loan_amount,
        "approved_loan_amount": approved_loan_amount,
        "disbursed_loan_amount": disbursed_loan_amount,
        "is_claim_request_exists": is_claim_request_exists,
        "application_submitted_at": application_submitted_at,
        "loan_apac_ref_los_number": loan_apac_ref_los_number,
    }
    new_customer_application = models.CustomerApplication(**record_to_be_added)
    db.add(new_customer_application)
    db.commit()
    db.refresh(new_customer_application)
    customer_application_inserted_record = new_customer_application.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_inserted_record": "customer_application_inserted_record"
        },
    }
    return res


async def put_customer_application_id(
    db: Session, raw_data: schemas.PutCustomerApplicationId
):
    id: str = raw_data.id
    application_id: str = raw_data.application_id
    external_id: str = raw_data.external_id
    dsa_id: str = raw_data.dsa_id
    customer_id: str = raw_data.customer_id
    product_id: str = raw_data.product_id
    address_id: str = raw_data.address_id
    income_id: str = raw_data.income_id
    applied_loan_amount: float = raw_data.applied_loan_amount
    approved_loan_amount: float = raw_data.approved_loan_amount
    disbursed_loan_amount: float = raw_data.disbursed_loan_amount
    loan_tenure: int = raw_data.loan_tenure
    stage: str = raw_data.stage
    sub_stage: str = raw_data.sub_stage
    status: str = raw_data.status
    claim_status: str = raw_data.claim_status
    sub_status: str = raw_data.sub_status
    status_description: str = raw_data.status_description
    loan_stage_name: str = raw_data.loan_stage_name
    consent_given_at: datetime.datetime = raw_data.consent_given_at
    application_submitted_at: datetime.datetime = raw_data.application_submitted_at
    bureau_ref_id: str = raw_data.bureau_ref_id
    integration_stage: str = raw_data.integration_stage
    customer_bank_id: str = raw_data.customer_bank_id
    coapplicant_id: str = raw_data.coapplicant_id
    is_claim_request_exists: bool = raw_data.is_claim_request_exists
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    loan_apac_ref_los_number: str = raw_data.loan_apac_ref_los_number
    loan_reference_id: str = raw_data.loan_reference_id
    provisional_letter: str = raw_data.provisional_letter
    ventile_score: str = raw_data.ventile_score

    query = db.query(models.CustomerApplication)
    query = query.filter(and_(models.CustomerApplication.id == id))
    customer_application_edited_record = query.first()

    if customer_application_edited_record:
        for key, value in {
            "id": id,
            "stage": stage,
            "dsa_id": dsa_id,
            "status": status,
            "income_id": income_id,
            "sub_stage": sub_stage,
            "address_id": address_id,
            "created_at": created_at,
            "product_id": product_id,
            "sub_status": sub_status,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "external_id": external_id,
            "loan_tenure": loan_tenure,
            "claim_status": claim_status,
            "bureau_ref_id": bureau_ref_id,
            "ventile_score": ventile_score,
            "application_id": application_id,
            "coapplicant_id": coapplicant_id,
            "loan_stage_name": loan_stage_name,
            "consent_given_at": consent_given_at,
            "customer_bank_id": customer_bank_id,
            "integration_stage": integration_stage,
            "loan_reference_id": loan_reference_id,
            "provisional_letter": provisional_letter,
            "status_description": status_description,
            "applied_loan_amount": applied_loan_amount,
            "approved_loan_amount": approved_loan_amount,
            "disbursed_loan_amount": disbursed_loan_amount,
            "is_claim_request_exists": is_claim_request_exists,
            "application_submitted_at": application_submitted_at,
            "loan_apac_ref_los_number": loan_apac_ref_los_number,
        }.items():
            setattr(customer_application_edited_record, key, value)

        db.commit()
        db.refresh(customer_application_edited_record)

        customer_application_edited_record = (
            customer_application_edited_record.to_dict()
            if hasattr(customer_application_edited_record, "to_dict")
            else vars(customer_application_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_edited_record": "customer_application_edited_record"
        },
    }
    return res


async def delete_customer_application_id(db: Session, id: int):

    query = db.query(models.CustomerApplication)
    query = query.filter(and_(models.CustomerApplication.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_application_deleted = record_to_delete.to_dict()
    else:
        customer_application_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_application_deleted": "customer_application_deleted"},
    }
    return res


async def get_customer_application_meta(db: Session):

    query = db.query(models.CustomerApplicationMeta)

    customer_application_meta_all = query.all()
    customer_application_meta_all = (
        [new_data.to_dict() for new_data in customer_application_meta_all]
        if customer_application_meta_all
        else customer_application_meta_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_application_meta_all": "customer_application_meta_all"},
    }
    return res


async def get_customer_application_meta_id(db: Session, id: int):

    query = db.query(models.CustomerApplicationMeta)
    query = query.filter(and_(models.CustomerApplicationMeta.id == id))

    customer_application_meta_one = query.first()

    customer_application_meta_one = (
        (
            customer_application_meta_one.to_dict()
            if hasattr(customer_application_meta_one, "to_dict")
            else vars(customer_application_meta_one)
        )
        if customer_application_meta_one
        else customer_application_meta_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_application_meta_one": "customer_application_meta_one"},
    }
    return res


async def post_customer_application_meta(
    db: Session, raw_data: schemas.PostCustomerApplicationMeta
):
    id: str = raw_data.id
    application_id: str = raw_data.application_id
    redirect_url: str = raw_data.redirect_url
    approved_date: datetime.datetime = raw_data.approved_date
    disbursed_date: datetime.datetime = raw_data.disbursed_date
    irr: float = raw_data.irr
    roi: float = raw_data.roi
    min_offered_roi: float = raw_data.min_offered_roi
    max_offered_roi: float = raw_data.max_offered_roi
    min_offered_loan: float = raw_data.min_offered_loan
    max_offered_loan: float = raw_data.max_offered_loan
    external_lead_id: str = raw_data.external_lead_id
    external_transaction_id: str = raw_data.external_transaction_id
    sales_person_id: str = raw_data.sales_person_id
    bank_branch_id: str = raw_data.bank_branch_id
    processing_fee: float = raw_data.processing_fee
    external_customer_id: str = raw_data.external_customer_id
    opportunity_id: str = raw_data.opportunity_id
    offered_loan_tenure: int = raw_data.offered_loan_tenure
    offered_irr: float = raw_data.offered_irr
    ckyc_transaction_id: str = raw_data.ckyc_transaction_id
    ckyc_search_status: str = raw_data.ckyc_search_status
    document_id: str = raw_data.document_id
    reference_id_1: str = raw_data.reference_id_1
    reference_id_2: str = raw_data.reference_id_2
    remarks: str = raw_data.remarks
    misc_1: str = raw_data.misc_1
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "id": id,
        "irr": irr,
        "roi": roi,
        "misc_1": misc_1,
        "remarks": remarks,
        "created_at": created_at,
        "updated_at": updated_at,
        "document_id": document_id,
        "offered_irr": offered_irr,
        "redirect_url": redirect_url,
        "approved_date": approved_date,
        "application_id": application_id,
        "bank_branch_id": bank_branch_id,
        "disbursed_date": disbursed_date,
        "opportunity_id": opportunity_id,
        "processing_fee": processing_fee,
        "reference_id_1": reference_id_1,
        "reference_id_2": reference_id_2,
        "max_offered_roi": max_offered_roi,
        "min_offered_roi": min_offered_roi,
        "sales_person_id": sales_person_id,
        "external_lead_id": external_lead_id,
        "max_offered_loan": max_offered_loan,
        "min_offered_loan": min_offered_loan,
        "ckyc_search_status": ckyc_search_status,
        "ckyc_transaction_id": ckyc_transaction_id,
        "offered_loan_tenure": offered_loan_tenure,
        "external_customer_id": external_customer_id,
        "external_transaction_id": external_transaction_id,
    }
    new_customer_application_meta = models.CustomerApplicationMeta(**record_to_be_added)
    db.add(new_customer_application_meta)
    db.commit()
    db.refresh(new_customer_application_meta)
    customer_application_meta_inserted_record = new_customer_application_meta.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_meta_inserted_record": "customer_application_meta_inserted_record"
        },
    }
    return res


async def put_customer_application_meta_id(
    db: Session, raw_data: schemas.PutCustomerApplicationMetaId
):
    id: str = raw_data.id
    application_id: str = raw_data.application_id
    redirect_url: str = raw_data.redirect_url
    approved_date: datetime.datetime = raw_data.approved_date
    disbursed_date: datetime.datetime = raw_data.disbursed_date
    irr: float = raw_data.irr
    roi: float = raw_data.roi
    min_offered_roi: float = raw_data.min_offered_roi
    max_offered_roi: float = raw_data.max_offered_roi
    min_offered_loan: float = raw_data.min_offered_loan
    max_offered_loan: float = raw_data.max_offered_loan
    external_lead_id: str = raw_data.external_lead_id
    external_transaction_id: str = raw_data.external_transaction_id
    sales_person_id: str = raw_data.sales_person_id
    bank_branch_id: str = raw_data.bank_branch_id
    processing_fee: float = raw_data.processing_fee
    external_customer_id: str = raw_data.external_customer_id
    opportunity_id: str = raw_data.opportunity_id
    offered_loan_tenure: int = raw_data.offered_loan_tenure
    offered_irr: float = raw_data.offered_irr
    ckyc_transaction_id: str = raw_data.ckyc_transaction_id
    ckyc_search_status: str = raw_data.ckyc_search_status
    document_id: str = raw_data.document_id
    reference_id_1: str = raw_data.reference_id_1
    reference_id_2: str = raw_data.reference_id_2
    remarks: str = raw_data.remarks
    misc_1: str = raw_data.misc_1
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.CustomerApplicationMeta)
    query = query.filter(and_(models.CustomerApplicationMeta.id == id))
    customer_application_meta_edited_record = query.first()

    if customer_application_meta_edited_record:
        for key, value in {
            "id": id,
            "irr": irr,
            "roi": roi,
            "misc_1": misc_1,
            "remarks": remarks,
            "created_at": created_at,
            "updated_at": updated_at,
            "document_id": document_id,
            "offered_irr": offered_irr,
            "redirect_url": redirect_url,
            "approved_date": approved_date,
            "application_id": application_id,
            "bank_branch_id": bank_branch_id,
            "disbursed_date": disbursed_date,
            "opportunity_id": opportunity_id,
            "processing_fee": processing_fee,
            "reference_id_1": reference_id_1,
            "reference_id_2": reference_id_2,
            "max_offered_roi": max_offered_roi,
            "min_offered_roi": min_offered_roi,
            "sales_person_id": sales_person_id,
            "external_lead_id": external_lead_id,
            "max_offered_loan": max_offered_loan,
            "min_offered_loan": min_offered_loan,
            "ckyc_search_status": ckyc_search_status,
            "ckyc_transaction_id": ckyc_transaction_id,
            "offered_loan_tenure": offered_loan_tenure,
            "external_customer_id": external_customer_id,
            "external_transaction_id": external_transaction_id,
        }.items():
            setattr(customer_application_meta_edited_record, key, value)

        db.commit()
        db.refresh(customer_application_meta_edited_record)

        customer_application_meta_edited_record = (
            customer_application_meta_edited_record.to_dict()
            if hasattr(customer_application_meta_edited_record, "to_dict")
            else vars(customer_application_meta_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_meta_edited_record": "customer_application_meta_edited_record"
        },
    }
    return res


async def delete_customer_application_meta_id(db: Session, id: int):

    query = db.query(models.CustomerApplicationMeta)
    query = query.filter(and_(models.CustomerApplicationMeta.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_application_meta_deleted = record_to_delete.to_dict()
    else:
        customer_application_meta_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_meta_deleted": "customer_application_meta_deleted"
        },
    }
    return res


async def get_customer_application_activity(db: Session):

    query = db.query(models.CustomerApplicationActivity)

    customer_application_activity_all = query.all()
    customer_application_activity_all = (
        [new_data.to_dict() for new_data in customer_application_activity_all]
        if customer_application_activity_all
        else customer_application_activity_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_activity_all": "customer_application_activity_all"
        },
    }
    return res


async def get_customer_application_activity_id(db: Session, id: int):

    query = db.query(models.CustomerApplicationActivity)
    query = query.filter(and_(models.CustomerApplicationActivity.id == id))

    customer_application_activity_one = query.first()

    customer_application_activity_one = (
        (
            customer_application_activity_one.to_dict()
            if hasattr(customer_application_activity_one, "to_dict")
            else vars(customer_application_activity_one)
        )
        if customer_application_activity_one
        else customer_application_activity_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_activity_one": "customer_application_activity_one"
        },
    }
    return res


async def post_customer_application_activity(
    db: Session, raw_data: schemas.PostCustomerApplicationActivity
):
    id: str = raw_data.id
    application_type: str = raw_data.application_type
    application_id: str = raw_data.application_id
    field: str = raw_data.field
    from_value: str = raw_data.from_value
    to_value: str = raw_data.to_value
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    updated_by: str = raw_data.updated_by

    record_to_be_added = {
        "id": id,
        "field": field,
        "to_value": to_value,
        "created_at": created_at,
        "from_value": from_value,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "application_id": application_id,
        "application_type": application_type,
    }
    new_customer_application_activity = models.CustomerApplicationActivity(
        **record_to_be_added
    )
    db.add(new_customer_application_activity)
    db.commit()
    db.refresh(new_customer_application_activity)
    customer_application_activity_inserted_record = (
        new_customer_application_activity.to_dict()
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_activity_inserted_record": "customer_application_activity_inserted_record"
        },
    }
    return res


async def put_customer_application_activity_id(
    db: Session, raw_data: schemas.PutCustomerApplicationActivityId
):
    id: str = raw_data.id
    application_type: str = raw_data.application_type
    application_id: str = raw_data.application_id
    field: str = raw_data.field
    from_value: str = raw_data.from_value
    to_value: str = raw_data.to_value
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    updated_by: str = raw_data.updated_by

    query = db.query(models.CustomerApplicationActivity)
    query = query.filter(and_(models.CustomerApplicationActivity.id == id))
    customer_application_activity_edited_record = query.first()

    if customer_application_activity_edited_record:
        for key, value in {
            "id": id,
            "field": field,
            "to_value": to_value,
            "created_at": created_at,
            "from_value": from_value,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "application_id": application_id,
            "application_type": application_type,
        }.items():
            setattr(customer_application_activity_edited_record, key, value)

        db.commit()
        db.refresh(customer_application_activity_edited_record)

        customer_application_activity_edited_record = (
            customer_application_activity_edited_record.to_dict()
            if hasattr(customer_application_activity_edited_record, "to_dict")
            else vars(customer_application_activity_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_activity_edited_record": "customer_application_activity_edited_record"
        },
    }
    return res


async def delete_customer_application_activity_id(db: Session, id: int):

    query = db.query(models.CustomerApplicationActivity)
    query = query.filter(and_(models.CustomerApplicationActivity.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_application_activity_deleted = record_to_delete.to_dict()
    else:
        customer_application_activity_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_application_activity_deleted": "customer_application_activity_deleted"
        },
    }
    return res
