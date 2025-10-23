from sqlalchemy.orm import Session, aliased
from database import SessionLocal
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


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def get_lead_sources_id(db: Session, id: int):

    query = db.query(models.LeadSources)
    query = query.filter(and_(models.LeadSources.id == id))

    lead_sources_one = query.first()

    lead_sources_one = (
        (
            lead_sources_one.to_dict()
            if hasattr(lead_sources_one, "to_dict")
            else vars(lead_sources_one)
        )
        if lead_sources_one
        else lead_sources_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_one": lead_sources_one},
    }
    return res


async def delete_lead_sources_id(db: Session, id: int):

    query = db.query(models.LeadSources)
    query = query.filter(and_(models.LeadSources.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_sources_deleted = record_to_delete.to_dict()
    else:
        lead_sources_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_deleted": lead_sources_deleted},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    phone: str = raw_data.phone
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_active: int = raw_data.is_active
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "status": status,
        "role_id": role_id,
        "is_active": is_active,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "created_by": created_by,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "password_hash": password_hash,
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


async def delete_lead_statuses_id(db: Session, id: int):

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_statuses_deleted = record_to_delete.to_dict()
    else:
        lead_statuses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_deleted": lead_statuses_deleted},
    }
    return res


async def get_lead_campaign_tracking(db: Session):

    query = db.query(models.LeadCampaignTracking)

    lead_campaign_tracking_all = query.all()
    lead_campaign_tracking_all = (
        [new_data.to_dict() for new_data in lead_campaign_tracking_all]
        if lead_campaign_tracking_all
        else lead_campaign_tracking_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_campaign_tracking_all": lead_campaign_tracking_all},
    }
    return res


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def get_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def get_lead_statuses(db: Session):

    query = db.query(models.LeadStatuses)

    lead_statuses_all = query.all()
    lead_statuses_all = (
        [new_data.to_dict() for new_data in lead_statuses_all]
        if lead_statuses_all
        else lead_statuses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_all": lead_statuses_all},
    }
    return res


async def post_leads(db: Session, raw_data: schemas.PostLeads):
    owner_id: int = raw_data.owner_id
    source_id: int = raw_data.source_id
    status_id: int = raw_data.status_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    company: str = raw_data.company
    title: str = raw_data.title
    email: str = raw_data.email
    phone: str = raw_data.phone
    value_potential: float = raw_data.value_potential
    priority: str = raw_data.priority
    next_followup_date: str = raw_data.next_followup_date
    is_converted: int = raw_data.is_converted
    is_spam: int = raw_data.is_spam
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by
    deleted_at: str = raw_data.deleted_at

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "title": title,
        "company": company,
        "is_spam": is_spam,
        "owner_id": owner_id,
        "priority": priority,
        "last_name": last_name,
        "source_id": source_id,
        "status_id": status_id,
        "created_at": created_at,
        "created_by": created_by,
        "deleted_at": deleted_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "is_converted": is_converted,
        "value_potential": value_potential,
        "next_followup_date": next_followup_date,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def delete_follow_ups_id(db: Session, id: int):

    query = db.query(models.FollowUps)
    query = query.filter(and_(models.FollowUps.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        follow_ups_deleted = record_to_delete.to_dict()
    else:
        follow_ups_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"follow_ups_deleted": follow_ups_deleted},
    }
    return res


async def put_leads_id(db: Session, raw_data: schemas.PutLeadsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    source_id: int = raw_data.source_id
    status_id: int = raw_data.status_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    company: str = raw_data.company
    title: str = raw_data.title
    email: str = raw_data.email
    phone: str = raw_data.phone
    value_potential: float = raw_data.value_potential
    priority: str = raw_data.priority
    next_followup_date: str = raw_data.next_followup_date
    is_converted: int = raw_data.is_converted
    is_spam: int = raw_data.is_spam
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by
    deleted_at: str = raw_data.deleted_at

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "title": title,
            "company": company,
            "is_spam": is_spam,
            "owner_id": owner_id,
            "priority": priority,
            "last_name": last_name,
            "source_id": source_id,
            "status_id": status_id,
            "created_at": created_at,
            "created_by": created_by,
            "deleted_at": deleted_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "is_converted": is_converted,
            "value_potential": value_potential,
            "next_followup_date": next_followup_date,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()
        db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def post_lead_campaign_tracking(
    db: Session, raw_data: schemas.PostLeadCampaignTracking
):
    lead_id: int = raw_data.lead_id
    campaign_id: int = raw_data.campaign_id
    interaction_date: str = raw_data.interaction_date
    response_status: str = raw_data.response_status
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "lead_id": lead_id,
        "created_at": created_at,
        "campaign_id": campaign_id,
        "response_status": response_status,
        "interaction_date": interaction_date,
    }
    new_lead_campaign_tracking = models.LeadCampaignTracking(**record_to_be_added)
    db.add(new_lead_campaign_tracking)
    db.commit()
    db.refresh(new_lead_campaign_tracking)
    lead_campaign_tracking_inserted_record = new_lead_campaign_tracking.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "lead_campaign_tracking_inserted_record": lead_campaign_tracking_inserted_record
        },
    }
    return res


async def put_lead_statuses_id(db: Session, raw_data: schemas.PutLeadStatusesId):
    id: int = raw_data.id
    status_name: str = raw_data.status_name
    description: str = raw_data.description
    is_final: int = raw_data.is_final
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))
    lead_statuses_edited_record = query.first()

    if lead_statuses_edited_record:
        for key, value in {
            "id": id,
            "is_final": is_final,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "status_name": status_name,
        }.items():
            setattr(lead_statuses_edited_record, key, value)

        db.commit()
        db.refresh(lead_statuses_edited_record)

        lead_statuses_edited_record = (
            lead_statuses_edited_record.to_dict()
            if hasattr(lead_statuses_edited_record, "to_dict")
            else vars(lead_statuses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_edited_record": lead_statuses_edited_record},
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


async def post_lead_statuses(db: Session, raw_data: schemas.PostLeadStatuses):
    status_name: str = raw_data.status_name
    description: str = raw_data.description
    is_final: int = raw_data.is_final
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "is_final": is_final,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "status_name": status_name,
    }
    new_lead_statuses = models.LeadStatuses(**record_to_be_added)
    db.add(new_lead_statuses)
    db.commit()
    db.refresh(new_lead_statuses)
    lead_statuses_inserted_record = new_lead_statuses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_inserted_record": lead_statuses_inserted_record},
    }
    return res


async def get_lead_sources(db: Session):

    query = db.query(models.LeadSources)

    lead_sources_all = query.all()
    lead_sources_all = (
        [new_data.to_dict() for new_data in lead_sources_all]
        if lead_sources_all
        else lead_sources_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_all": lead_sources_all},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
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


async def get_follow_ups(db: Session):

    query = db.query(models.FollowUps)

    follow_ups_all = query.all()
    follow_ups_all = (
        [new_data.to_dict() for new_data in follow_ups_all]
        if follow_ups_all
        else follow_ups_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"follow_ups_all": follow_ups_all},
    }
    return res


async def get_lead_statuses_id(db: Session, id: int):

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))

    lead_statuses_one = query.first()

    lead_statuses_one = (
        (
            lead_statuses_one.to_dict()
            if hasattr(lead_statuses_one, "to_dict")
            else vars(lead_statuses_one)
        )
        if lead_statuses_one
        else lead_statuses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_one": lead_statuses_one},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    campaign_name: str = raw_data.campaign_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    budget: float = raw_data.budget
    actual_cost: float = raw_data.actual_cost
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "budget": budget,
            "status": status,
            "end_date": end_date,
            "created_at": created_at,
            "created_by": created_by,
            "start_date": start_date,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "actual_cost": actual_cost,
            "description": description,
            "campaign_name": campaign_name,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def get_leads(db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def put_lead_sources_id(db: Session, raw_data: schemas.PutLeadSourcesId):
    id: int = raw_data.id
    source_name: str = raw_data.source_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.LeadSources)
    query = query.filter(and_(models.LeadSources.id == id))
    lead_sources_edited_record = query.first()

    if lead_sources_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "source_name": source_name,
        }.items():
            setattr(lead_sources_edited_record, key, value)

        db.commit()
        db.refresh(lead_sources_edited_record)

        lead_sources_edited_record = (
            lead_sources_edited_record.to_dict()
            if hasattr(lead_sources_edited_record, "to_dict")
            else vars(lead_sources_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_edited_record": lead_sources_edited_record},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    phone: str = raw_data.phone
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_active: int = raw_data.is_active
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "status": status,
            "role_id": role_id,
            "is_active": is_active,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "created_by": created_by,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "password_hash": password_hash,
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


async def get_follow_ups_id(db: Session, id: int):

    query = db.query(models.FollowUps)
    query = query.filter(and_(models.FollowUps.id == id))

    follow_ups_one = query.first()

    follow_ups_one = (
        (
            follow_ups_one.to_dict()
            if hasattr(follow_ups_one, "to_dict")
            else vars(follow_ups_one)
        )
        if follow_ups_one
        else follow_ups_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"follow_ups_one": follow_ups_one},
    }
    return res


async def post_follow_ups(db: Session, raw_data: schemas.PostFollowUps):
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    campaign_id: int = raw_data.campaign_id
    followup_date: str = raw_data.followup_date
    followup_type: str = raw_data.followup_type
    notes: str = raw_data.notes
    outcome: str = raw_data.outcome
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "lead_id": lead_id,
        "outcome": outcome,
        "user_id": user_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "campaign_id": campaign_id,
        "followup_date": followup_date,
        "followup_type": followup_type,
    }
    new_follow_ups = models.FollowUps(**record_to_be_added)
    db.add(new_follow_ups)
    db.commit()
    db.refresh(new_follow_ups)
    follow_ups_inserted_record = new_follow_ups.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"follow_ups_inserted_record": follow_ups_inserted_record},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    campaign_name: str = raw_data.campaign_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    budget: float = raw_data.budget
    actual_cost: float = raw_data.actual_cost
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "budget": budget,
        "status": status,
        "end_date": end_date,
        "created_at": created_at,
        "created_by": created_by,
        "start_date": start_date,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "actual_cost": actual_cost,
        "description": description,
        "campaign_name": campaign_name,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def put_lead_campaign_tracking_id(
    db: Session, raw_data: schemas.PutLeadCampaignTrackingId
):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    campaign_id: int = raw_data.campaign_id
    interaction_date: str = raw_data.interaction_date
    response_status: str = raw_data.response_status
    created_at: str = raw_data.created_at

    query = db.query(models.LeadCampaignTracking)
    query = query.filter(and_(models.LeadCampaignTracking.id == id))
    lead_campaign_tracking_edited_record = query.first()

    if lead_campaign_tracking_edited_record:
        for key, value in {
            "id": id,
            "lead_id": lead_id,
            "created_at": created_at,
            "campaign_id": campaign_id,
            "response_status": response_status,
            "interaction_date": interaction_date,
        }.items():
            setattr(lead_campaign_tracking_edited_record, key, value)

        db.commit()
        db.refresh(lead_campaign_tracking_edited_record)

        lead_campaign_tracking_edited_record = (
            lead_campaign_tracking_edited_record.to_dict()
            if hasattr(lead_campaign_tracking_edited_record, "to_dict")
            else vars(lead_campaign_tracking_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "lead_campaign_tracking_edited_record": lead_campaign_tracking_edited_record
        },
    }
    return res


async def get_lead_campaign_tracking_id(db: Session, id: int):

    query = db.query(models.LeadCampaignTracking)
    query = query.filter(and_(models.LeadCampaignTracking.id == id))

    lead_campaign_tracking_one = query.first()

    lead_campaign_tracking_one = (
        (
            lead_campaign_tracking_one.to_dict()
            if hasattr(lead_campaign_tracking_one, "to_dict")
            else vars(lead_campaign_tracking_one)
        )
        if lead_campaign_tracking_one
        else lead_campaign_tracking_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_campaign_tracking_one": lead_campaign_tracking_one},
    }
    return res


async def post_lead_sources(db: Session, raw_data: schemas.PostLeadSources):
    source_name: str = raw_data.source_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "source_name": source_name,
    }
    new_lead_sources = models.LeadSources(**record_to_be_added)
    db.add(new_lead_sources)
    db.commit()
    db.refresh(new_lead_sources)
    lead_sources_inserted_record = new_lead_sources.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_inserted_record": lead_sources_inserted_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def put_follow_ups_id(db: Session, raw_data: schemas.PutFollowUpsId):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    campaign_id: int = raw_data.campaign_id
    followup_date: str = raw_data.followup_date
    followup_type: str = raw_data.followup_type
    notes: str = raw_data.notes
    outcome: str = raw_data.outcome
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.FollowUps)
    query = query.filter(and_(models.FollowUps.id == id))
    follow_ups_edited_record = query.first()

    if follow_ups_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "lead_id": lead_id,
            "outcome": outcome,
            "user_id": user_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "campaign_id": campaign_id,
            "followup_date": followup_date,
            "followup_type": followup_type,
        }.items():
            setattr(follow_ups_edited_record, key, value)

        db.commit()
        db.refresh(follow_ups_edited_record)

        follow_ups_edited_record = (
            follow_ups_edited_record.to_dict()
            if hasattr(follow_ups_edited_record, "to_dict")
            else vars(follow_ups_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"follow_ups_edited_record": follow_ups_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def delete_lead_campaign_tracking_id(db: Session, id: int):

    query = db.query(models.LeadCampaignTracking)
    query = query.filter(and_(models.LeadCampaignTracking.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_campaign_tracking_deleted = record_to_delete.to_dict()
    else:
        lead_campaign_tracking_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_campaign_tracking_deleted": lead_campaign_tracking_deleted},
    }
    return res


async def delete_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res
