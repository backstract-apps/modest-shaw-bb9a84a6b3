from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color_code: str = raw_data.color_code
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "color_code": color_code,
            "created_at": created_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    full_name: str = raw_data.full_name
    is_active: int = raw_data.is_active
    last_login: str = raw_data.last_login
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "is_active": is_active,
        "created_at": created_at,
        "last_login": last_login,
        "updated_at": updated_at,
        "hashed_password": hashed_password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_user_settings_id(db: Session, raw_data: schemas.PutUserSettingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    theme_preference: str = raw_data.theme_preference
    notification_enabled: int = raw_data.notification_enabled
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))
    user_settings_edited_record = query.first()

    if user_settings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at": created_at,
            "theme_preference": theme_preference,
            "notification_enabled": notification_enabled,
        }.items():
            setattr(user_settings_edited_record, key, value)

        db.commit()
        db.refresh(user_settings_edited_record)

        user_settings_edited_record = (
            user_settings_edited_record.to_dict()
            if hasattr(user_settings_edited_record, "to_dict")
            else vars(user_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_edited_record": user_settings_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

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
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_user_settings(db: Session):

    query = db.query(models.UserSettings)

    user_settings_all = query.all()
    user_settings_all = (
        [new_data.to_dict() for new_data in user_settings_all]
        if user_settings_all
        else user_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_all": user_settings_all},
    }
    return res


async def post_user_settings(db: Session, raw_data: schemas.PostUserSettings):
    user_id: int = raw_data.user_id
    theme_preference: str = raw_data.theme_preference
    notification_enabled: int = raw_data.notification_enabled
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "theme_preference": theme_preference,
        "notification_enabled": notification_enabled,
    }
    new_user_settings = models.UserSettings(**record_to_be_added)
    db.add(new_user_settings)
    db.commit()
    db.refresh(new_user_settings)
    user_settings_inserted_record = new_user_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_inserted_record": user_settings_inserted_record},
    }
    return res


async def get_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    task_tags_one = query.first()

    task_tags_one = (
        (
            task_tags_one.to_dict()
            if hasattr(task_tags_one, "to_dict")
            else vars(task_tags_one)
        )
        if task_tags_one
        else task_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_one": task_tags_one},
    }
    return res


async def put_task_tags_task_id(db: Session, raw_data: schemas.PutTaskTagsTaskId):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))
    task_tags_edited_record = query.first()

    if task_tags_edited_record:
        for key, value in {
            "tag_id": tag_id,
            "task_id": task_id,
            "created_at": created_at,
        }.items():
            setattr(task_tags_edited_record, key, value)

        db.commit()
        db.refresh(task_tags_edited_record)

        task_tags_edited_record = (
            task_tags_edited_record.to_dict()
            if hasattr(task_tags_edited_record, "to_dict")
            else vars(task_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_edited_record": task_tags_edited_record},
    }
    return res


async def get_lists_id(db: Session, id: int):

    query = db.query(models.Lists)
    query = query.filter(and_(models.Lists.id == id))

    lists_one = query.first()

    lists_one = (
        (lists_one.to_dict() if hasattr(lists_one, "to_dict") else vars(lists_one))
        if lists_one
        else lists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_one": lists_one},
    }
    return res


async def post_lists(db: Session, raw_data: schemas.PostLists):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    sort_order: int = raw_data.sort_order
    is_default_inbox: int = raw_data.is_default_inbox
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "created_at": created_at,
        "sort_order": sort_order,
        "is_default_inbox": is_default_inbox,
    }
    new_lists = models.Lists(**record_to_be_added)
    db.add(new_lists)
    db.commit()
    db.refresh(new_lists)
    lists_inserted_record = new_lists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_inserted_record": lists_inserted_record},
    }
    return res


async def put_lists_id(db: Session, raw_data: schemas.PutListsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    sort_order: int = raw_data.sort_order
    is_default_inbox: int = raw_data.is_default_inbox
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Lists)
    query = query.filter(and_(models.Lists.id == id))
    lists_edited_record = query.first()

    if lists_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at": created_at,
            "sort_order": sort_order,
            "is_default_inbox": is_default_inbox,
        }.items():
            setattr(lists_edited_record, key, value)

        db.commit()
        db.refresh(lists_edited_record)

        lists_edited_record = (
            lists_edited_record.to_dict()
            if hasattr(lists_edited_record, "to_dict")
            else vars(lists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_edited_record": lists_edited_record},
    }
    return res


async def delete_lists_id(db: Session, id: int):

    query = db.query(models.Lists)
    query = query.filter(and_(models.Lists.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lists_deleted = record_to_delete.to_dict()
    else:
        lists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_deleted": lists_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    user_id: int = raw_data.user_id
    list_id: int = raw_data.list_id
    title: str = raw_data.title
    due_date: str = convert_to_datetime(raw_data.due_date)
    priority: str = raw_data.priority
    status: str = raw_data.status
    recurrence_rule: str = raw_data.recurrence_rule
    completed_at: str = convert_to_datetime(raw_data.completed_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "list_id": list_id,
        "user_id": user_id,
        "due_date": due_date,
        "priority": priority,
        "created_at": created_at,
        "completed_at": completed_at,
        "recurrence_rule": recurrence_rule,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    list_id: int = raw_data.list_id
    title: str = raw_data.title
    due_date: str = convert_to_datetime(raw_data.due_date)
    priority: str = raw_data.priority
    status: str = raw_data.status
    recurrence_rule: str = raw_data.recurrence_rule
    completed_at: str = convert_to_datetime(raw_data.completed_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "list_id": list_id,
            "user_id": user_id,
            "due_date": due_date,
            "priority": priority,
            "created_at": created_at,
            "completed_at": completed_at,
            "recurrence_rule": recurrence_rule,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_tags_deleted = record_to_delete.to_dict()
    else:
        task_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_deleted": task_tags_deleted},
    }
    return res


async def get_task_tags(db: Session):

    query = db.query(models.TaskTags)

    task_tags_all = query.all()
    task_tags_all = (
        [new_data.to_dict() for new_data in task_tags_all]
        if task_tags_all
        else task_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_all": task_tags_all},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    full_name: str = raw_data.full_name
    is_active: int = raw_data.is_active
    last_login: str = raw_data.last_login
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "is_active": is_active,
            "created_at": created_at,
            "last_login": last_login,
            "updated_at": updated_at,
            "hashed_password": hashed_password,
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
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_user_settings_id(db: Session, id: int):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_settings_deleted = record_to_delete.to_dict()
    else:
        user_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_deleted": user_settings_deleted},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def post_task_tags(db: Session, raw_data: schemas.PostTaskTags):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "tag_id": tag_id,
        "task_id": task_id,
        "created_at": created_at,
    }
    new_task_tags = models.TaskTags(**record_to_be_added)
    db.add(new_task_tags)
    db.commit()
    db.refresh(new_task_tags)
    task_tags_inserted_record = new_task_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_inserted_record": task_tags_inserted_record},
    }
    return res


async def get_lists(db: Session):

    query = db.query(models.Lists)

    lists_all = query.all()
    lists_all = (
        [new_data.to_dict() for new_data in lists_all] if lists_all else lists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_all": lists_all},
    }
    return res


async def get_user_settings_id(db: Session, id: int):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    user_settings_one = query.first()

    user_settings_one = (
        (
            user_settings_one.to_dict()
            if hasattr(user_settings_one, "to_dict")
            else vars(user_settings_one)
        )
        if user_settings_one
        else user_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_one": user_settings_one},
    }
    return res


async def post_tags(db: Session, raw_data: schemas.PostTags):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color_code: str = raw_data.color_code
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "color_code": color_code,
        "created_at": created_at,
    }
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res
