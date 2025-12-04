from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    full_name: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    full_name: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    notification_enabled: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    notification_enabled: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Lists(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_default_inbox: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLists(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_default_inbox: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[int]=None
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    recurrence_rule: Optional[str]=None
    completed_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[int]=None
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    recurrence_rule: Optional[str]=None
    completed_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutTagsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    full_name: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    notification_enabled: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    notification_enabled: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLists(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_default_inbox: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_default_inbox: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[int]=None
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    recurrence_rule: Optional[str]=None
    completed_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    recurrence_rule: Optional[str]=None
    completed_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    full_name: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
