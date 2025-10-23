from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeadSources(BaseModel):
    source_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeadSources(BaseModel):
    source_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeadStatuses(BaseModel):
    status_name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeadStatuses(BaseModel):
    status_name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    owner_id: Optional[int]=None
    source_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    value_potential: Optional[float]=None
    priority: Optional[str]=None
    next_followup_date: Optional[Any]=None
    is_converted: Optional[int]=None
    is_spam: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    deleted_at: Optional[Any]=None


class ReadLeads(BaseModel):
    owner_id: Optional[int]=None
    source_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    value_potential: Optional[float]=None
    priority: Optional[str]=None
    next_followup_date: Optional[Any]=None
    is_converted: Optional[int]=None
    is_spam: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    deleted_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    budget: Optional[float]=None
    actual_cost: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadCampaigns(BaseModel):
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    budget: Optional[float]=None
    actual_cost: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class FollowUps(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    followup_date: Optional[Any]=None
    followup_type: Optional[str]=None
    notes: Optional[str]=None
    outcome: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadFollowUps(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    followup_date: Optional[Any]=None
    followup_type: Optional[str]=None
    notes: Optional[str]=None
    outcome: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeadCampaignTracking(BaseModel):
    lead_id: Optional[int]=None
    campaign_id: Optional[int]=None
    interaction_date: Optional[Any]=None
    response_status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadLeadCampaignTracking(BaseModel):
    lead_id: Optional[int]=None
    campaign_id: Optional[int]=None
    interaction_date: Optional[Any]=None
    response_status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    owner_id: Optional[int]=None
    source_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    value_potential: Optional[Any]=None
    priority: Optional[str]=None
    next_followup_date: Optional[str]=None
    is_converted: Optional[int]=None
    is_spam: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    source_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    value_potential: Optional[Any]=None
    priority: Optional[str]=None
    next_followup_date: Optional[str]=None
    is_converted: Optional[int]=None
    is_spam: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeadCampaignTracking(BaseModel):
    lead_id: Optional[int]=None
    campaign_id: Optional[int]=None
    interaction_date: Optional[str]=None
    response_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadStatusesId(BaseModel):
    id: Optional[int]=None
    status_name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeadStatuses(BaseModel):
    status_name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    budget: Optional[Any]=None
    actual_cost: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutLeadSourcesId(BaseModel):
    id: Optional[int]=None
    source_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PostFollowUps(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    followup_date: Optional[str]=None
    followup_type: Optional[str]=None
    notes: Optional[str]=None
    outcome: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    budget: Optional[Any]=None
    actual_cost: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutLeadCampaignTrackingId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    campaign_id: Optional[int]=None
    interaction_date: Optional[str]=None
    response_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeadSources(BaseModel):
    source_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFollowUpsId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    followup_date: Optional[str]=None
    followup_type: Optional[str]=None
    notes: Optional[str]=None
    outcome: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

