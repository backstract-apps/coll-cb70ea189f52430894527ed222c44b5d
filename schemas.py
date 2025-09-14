from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class LoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[Any]=None
    purpose: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[Any]=None
    purpose: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Role(BaseModel):
    id: str
    name: str
    alias: str
    description: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadRole(BaseModel):
    id: str
    name: str
    alias: str
    description: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class User(BaseModel):
    id: str
    email: str
    password_hash: str
    name: str
    role_id: str
    phone: Optional[str]=None
    avatar: Optional[str]=None
    bio: Optional[str]=None
    email_notifications: Optional[bool]=None
    push_notifications: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    last_login: Optional[datetime.time]=None
    reset_token: Optional[str]=None
    reset_token_expiry: Optional[datetime.time]=None
    is_active: Optional[bool]=None
    email_verified: Optional[bool]=None
    email_verification_token: Optional[str]=None
    email_verification_expiry: Optional[datetime.time]=None


class ReadUser(BaseModel):
    id: str
    email: str
    password_hash: str
    name: str
    role_id: str
    phone: Optional[str]=None
    avatar: Optional[str]=None
    bio: Optional[str]=None
    email_notifications: Optional[bool]=None
    push_notifications: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    last_login: Optional[datetime.time]=None
    reset_token: Optional[str]=None
    reset_token_expiry: Optional[datetime.time]=None
    is_active: Optional[bool]=None
    email_verified: Optional[bool]=None
    email_verification_token: Optional[str]=None
    email_verification_expiry: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class UserPermission(BaseModel):
    id: str
    user_id: str
    permission_id: str
    created_at: Optional[datetime.time]=None


class ReadUserPermission(BaseModel):
    id: str
    user_id: str
    permission_id: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Permission(BaseModel):
    id: str
    name: str
    description: Optional[str]=None
    resource: str
    action: str
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadPermission(BaseModel):
    id: str
    name: str
    description: Optional[str]=None
    resource: str
    action: str
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class RolePermission(BaseModel):
    id: str
    role_id: str
    permission_id: str
    created_at: Optional[datetime.time]=None


class ReadRolePermission(BaseModel):
    id: str
    role_id: str
    permission_id: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class ApiKey(BaseModel):
    id: str
    name: str
    key: str
    description: Optional[str]=None
    permissions: Dict
    is_active: Optional[bool]=None
    expires_at: Optional[datetime.time]=None
    last_used: Optional[datetime.time]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    created_by: Optional[str]=None


class ReadApiKey(BaseModel):
    id: str
    name: str
    key: str
    description: Optional[str]=None
    permissions: Dict
    is_active: Optional[bool]=None
    expires_at: Optional[datetime.time]=None
    last_used: Optional[datetime.time]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    created_by: Optional[str]=None
    class Config:
        from_attributes = True


class Customer(BaseModel):
    id: str
    customer_id: str
    mobile: Optional[str]=None
    email: Optional[str]=None
    first_name: Optional[str]=None
    middle_name: Optional[str]=None
    last_name: Optional[str]=None
    father_fname: Optional[str]=None
    father_mname: Optional[str]=None
    father_lname: Optional[str]=None
    mother_fname: Optional[str]=None
    mother_mname: Optional[str]=None
    mother_lname: Optional[str]=None
    is_mobile_number_verified: Optional[bool]=None
    is_email_verified: Optional[bool]=None
    gender: Optional[str]=None
    pan: Optional[str]=None
    profession_type: Optional[str]=None
    marital_status: Optional[str]=None
    designation: Optional[str]=None
    sp_mobile_number: Optional[str]=None
    password_hash: Optional[str]=None
    google_id: Optional[str]=None
    facebook_id: Optional[str]=None
    source_from: Optional[str]=None
    utm_source: Optional[str]=None
    utm_medium: Optional[str]=None
    utm_campaign: Optional[str]=None
    utm_channel: Optional[str]=None
    ad_group_id: Optional[str]=None
    campaign_id: Optional[str]=None
    utm_term: Optional[str]=None
    ad: Optional[str]=None
    mt: Optional[str]=None
    adpos: Optional[str]=None
    gad: Optional[str]=None
    gclid: Optional[str]=None
    device_type: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomer(BaseModel):
    id: str
    customer_id: str
    mobile: Optional[str]=None
    email: Optional[str]=None
    first_name: Optional[str]=None
    middle_name: Optional[str]=None
    last_name: Optional[str]=None
    father_fname: Optional[str]=None
    father_mname: Optional[str]=None
    father_lname: Optional[str]=None
    mother_fname: Optional[str]=None
    mother_mname: Optional[str]=None
    mother_lname: Optional[str]=None
    is_mobile_number_verified: Optional[bool]=None
    is_email_verified: Optional[bool]=None
    gender: Optional[str]=None
    pan: Optional[str]=None
    profession_type: Optional[str]=None
    marital_status: Optional[str]=None
    designation: Optional[str]=None
    sp_mobile_number: Optional[str]=None
    password_hash: Optional[str]=None
    google_id: Optional[str]=None
    facebook_id: Optional[str]=None
    source_from: Optional[str]=None
    utm_source: Optional[str]=None
    utm_medium: Optional[str]=None
    utm_campaign: Optional[str]=None
    utm_channel: Optional[str]=None
    ad_group_id: Optional[str]=None
    campaign_id: Optional[str]=None
    utm_term: Optional[str]=None
    ad: Optional[str]=None
    mt: Optional[str]=None
    adpos: Optional[str]=None
    gad: Optional[str]=None
    gclid: Optional[str]=None
    device_type: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CustomerMeta(BaseModel):
    id: str
    customer_id: str
    secondary_mobile: Optional[str]=None
    secondary_email: Optional[str]=None
    spouse_name: Optional[str]=None
    expected_retirement_age: Optional[int]=None
    no_of_earning_members: Optional[int]=None
    no_of_family_members: Optional[int]=None
    email_consent: Optional[bool]=None
    notification_consent: Optional[bool]=None
    whatsapp_consent: Optional[bool]=None
    sms_consent: Optional[bool]=None
    profile_picture: Optional[str]=None
    firebase_token: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomerMeta(BaseModel):
    id: str
    customer_id: str
    secondary_mobile: Optional[str]=None
    secondary_email: Optional[str]=None
    spouse_name: Optional[str]=None
    expected_retirement_age: Optional[int]=None
    no_of_earning_members: Optional[int]=None
    no_of_family_members: Optional[int]=None
    email_consent: Optional[bool]=None
    notification_consent: Optional[bool]=None
    whatsapp_consent: Optional[bool]=None
    sms_consent: Optional[bool]=None
    profile_picture: Optional[str]=None
    firebase_token: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CustomerAddress(BaseModel):
    id: str
    customer_id: str
    address_type: str
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    address_line_3: Optional[str]=None
    pin_code: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    country: Optional[str]=None
    landmark: Optional[str]=None
    property_status: Optional[str]=None
    property_value: Optional[float]=None
    property_type: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomerAddress(BaseModel):
    id: str
    customer_id: str
    address_type: str
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    address_line_3: Optional[str]=None
    pin_code: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    country: Optional[str]=None
    landmark: Optional[str]=None
    property_status: Optional[str]=None
    property_value: Optional[float]=None
    property_type: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CustomerCompany(BaseModel):
    id: str
    customer_id: str
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[float]=None
    employment_start_date: Optional[datetime.time]=None
    employment_end_date: Optional[datetime.time]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[float]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomerCompany(BaseModel):
    id: str
    customer_id: str
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[float]=None
    employment_start_date: Optional[datetime.time]=None
    employment_end_date: Optional[datetime.time]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[float]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CustomerIncome(BaseModel):
    id: str
    customer_id: str
    customer_company_id: Optional[str]=None
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[float]=None
    employment_start_date: Optional[datetime.time]=None
    employment_end_date: Optional[datetime.time]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[float]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomerIncome(BaseModel):
    id: str
    customer_id: str
    customer_company_id: Optional[str]=None
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[float]=None
    employment_start_date: Optional[datetime.time]=None
    employment_end_date: Optional[datetime.time]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[float]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CustomerBankAccount(BaseModel):
    id: str
    customer_id: str
    bank_account_name: Optional[str]=None
    account_number: Optional[str]=None
    ifsc: Optional[str]=None
    account_type: Optional[str]=None
    branch: Optional[str]=None
    branch_code: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomerBankAccount(BaseModel):
    id: str
    customer_id: str
    bank_account_name: Optional[str]=None
    account_number: Optional[str]=None
    ifsc: Optional[str]=None
    account_type: Optional[str]=None
    branch: Optional[str]=None
    branch_code: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CallLog(BaseModel):
    id: str
    customer_id: str
    user_type: Optional[str]=None
    application_type: Optional[str]=None
    user_id: Optional[str]=None
    call_status: Optional[str]=None
    remarks: Optional[str]=None
    call_id: Optional[str]=None
    caller_id: Optional[str]=None
    disposition: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    created_by: Optional[str]=None


class ReadCallLog(BaseModel):
    id: str
    customer_id: str
    user_type: Optional[str]=None
    application_type: Optional[str]=None
    user_id: Optional[str]=None
    call_status: Optional[str]=None
    remarks: Optional[str]=None
    call_id: Optional[str]=None
    caller_id: Optional[str]=None
    disposition: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    created_by: Optional[str]=None
    class Config:
        from_attributes = True


class CustomerActivityLog(BaseModel):
    id: str
    customer_id: str
    application_type: Optional[str]=None
    application_id: Optional[str]=None
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    updated_by: Optional[str]=None


class ReadCustomerActivityLog(BaseModel):
    id: str
    customer_id: str
    application_type: Optional[str]=None
    application_id: Optional[str]=None
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    updated_by: Optional[str]=None
    class Config:
        from_attributes = True


class CustomerApplication(BaseModel):
    id: str
    application_id: str
    external_id: Optional[str]=None
    dsa_id: Optional[str]=None
    customer_id: str
    product_id: Optional[str]=None
    address_id: Optional[str]=None
    income_id: Optional[str]=None
    applied_loan_amount: Optional[float]=None
    approved_loan_amount: Optional[float]=None
    disbursed_loan_amount: Optional[float]=None
    loan_tenure: Optional[int]=None
    stage: Optional[str]=None
    sub_stage: Optional[str]=None
    status: Optional[str]=None
    claim_status: Optional[str]=None
    sub_status: Optional[str]=None
    status_description: Optional[str]=None
    loan_stage_name: Optional[str]=None
    consent_given_at: Optional[datetime.time]=None
    application_submitted_at: Optional[datetime.time]=None
    bureau_ref_id: Optional[str]=None
    integration_stage: Optional[str]=None
    customer_bank_id: Optional[str]=None
    coapplicant_id: Optional[str]=None
    is_claim_request_exists: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    loan_apac_ref_los_number: Optional[str]=None
    loan_reference_id: Optional[str]=None
    provisional_letter: Optional[str]=None
    ventile_score: Optional[str]=None


class ReadCustomerApplication(BaseModel):
    id: str
    application_id: str
    external_id: Optional[str]=None
    dsa_id: Optional[str]=None
    customer_id: str
    product_id: Optional[str]=None
    address_id: Optional[str]=None
    income_id: Optional[str]=None
    applied_loan_amount: Optional[float]=None
    approved_loan_amount: Optional[float]=None
    disbursed_loan_amount: Optional[float]=None
    loan_tenure: Optional[int]=None
    stage: Optional[str]=None
    sub_stage: Optional[str]=None
    status: Optional[str]=None
    claim_status: Optional[str]=None
    sub_status: Optional[str]=None
    status_description: Optional[str]=None
    loan_stage_name: Optional[str]=None
    consent_given_at: Optional[datetime.time]=None
    application_submitted_at: Optional[datetime.time]=None
    bureau_ref_id: Optional[str]=None
    integration_stage: Optional[str]=None
    customer_bank_id: Optional[str]=None
    coapplicant_id: Optional[str]=None
    is_claim_request_exists: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    loan_apac_ref_los_number: Optional[str]=None
    loan_reference_id: Optional[str]=None
    provisional_letter: Optional[str]=None
    ventile_score: Optional[str]=None
    class Config:
        from_attributes = True


class CustomerApplicationMeta(BaseModel):
    id: str
    application_id: str
    redirect_url: Optional[str]=None
    approved_date: Optional[datetime.time]=None
    disbursed_date: Optional[datetime.time]=None
    irr: Optional[float]=None
    roi: Optional[float]=None
    min_offered_roi: Optional[float]=None
    max_offered_roi: Optional[float]=None
    min_offered_loan: Optional[float]=None
    max_offered_loan: Optional[float]=None
    external_lead_id: Optional[str]=None
    external_transaction_id: Optional[str]=None
    sales_person_id: Optional[str]=None
    bank_branch_id: Optional[str]=None
    processing_fee: Optional[float]=None
    external_customer_id: Optional[str]=None
    opportunity_id: Optional[str]=None
    offered_loan_tenure: Optional[int]=None
    offered_irr: Optional[float]=None
    ckyc_transaction_id: Optional[str]=None
    ckyc_search_status: Optional[str]=None
    document_id: Optional[str]=None
    reference_id_1: Optional[str]=None
    reference_id_2: Optional[str]=None
    remarks: Optional[str]=None
    misc_1: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadCustomerApplicationMeta(BaseModel):
    id: str
    application_id: str
    redirect_url: Optional[str]=None
    approved_date: Optional[datetime.time]=None
    disbursed_date: Optional[datetime.time]=None
    irr: Optional[float]=None
    roi: Optional[float]=None
    min_offered_roi: Optional[float]=None
    max_offered_roi: Optional[float]=None
    min_offered_loan: Optional[float]=None
    max_offered_loan: Optional[float]=None
    external_lead_id: Optional[str]=None
    external_transaction_id: Optional[str]=None
    sales_person_id: Optional[str]=None
    bank_branch_id: Optional[str]=None
    processing_fee: Optional[float]=None
    external_customer_id: Optional[str]=None
    opportunity_id: Optional[str]=None
    offered_loan_tenure: Optional[int]=None
    offered_irr: Optional[float]=None
    ckyc_transaction_id: Optional[str]=None
    ckyc_search_status: Optional[str]=None
    document_id: Optional[str]=None
    reference_id_1: Optional[str]=None
    reference_id_2: Optional[str]=None
    remarks: Optional[str]=None
    misc_1: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CustomerApplicationActivity(BaseModel):
    id: str
    application_type: Optional[str]=None
    application_id: str
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    updated_by: Optional[str]=None


class ReadCustomerApplicationActivity(BaseModel):
    id: str
    application_type: Optional[str]=None
    application_id: str
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    updated_by: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    purpose: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsLoanId(BaseModel):
    loan_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    purpose: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRole(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    alias: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRoleId(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    alias: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUser(BaseModel):
    id: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    role_id: Optional[str]=None
    phone: Optional[str]=None
    avatar: Optional[str]=None
    bio: Optional[str]=None
    email_notifications: Optional[bool]=None
    push_notifications: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login: Optional[Any]=None
    reset_token: Optional[str]=None
    reset_token_expiry: Optional[Any]=None
    is_active: Optional[bool]=None
    email_verified: Optional[bool]=None
    email_verification_token: Optional[str]=None
    email_verification_expiry: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUserId(BaseModel):
    id: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    role_id: Optional[str]=None
    phone: Optional[str]=None
    avatar: Optional[str]=None
    bio: Optional[str]=None
    email_notifications: Optional[bool]=None
    push_notifications: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login: Optional[Any]=None
    reset_token: Optional[str]=None
    reset_token_expiry: Optional[Any]=None
    is_active: Optional[bool]=None
    email_verified: Optional[bool]=None
    email_verification_token: Optional[str]=None
    email_verification_expiry: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUserPermission(BaseModel):
    id: Optional[str]=None
    user_id: Optional[str]=None
    permission_id: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUserPermissionId(BaseModel):
    id: Optional[str]=None
    user_id: Optional[str]=None
    permission_id: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPermission(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    resource: Optional[str]=None
    action: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPermissionId(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    resource: Optional[str]=None
    action: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRolePermission(BaseModel):
    id: Optional[str]=None
    role_id: Optional[str]=None
    permission_id: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRolePermissionId(BaseModel):
    id: Optional[str]=None
    role_id: Optional[str]=None
    permission_id: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostApiKey(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    key: Optional[str]=None
    description: Optional[str]=None
    permissions: Optional[Any]=None
    is_active: Optional[bool]=None
    expires_at: Optional[Any]=None
    last_used: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[str]=None

    class Config:
        from_attributes = True



class PutApiKeyId(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    key: Optional[str]=None
    description: Optional[str]=None
    permissions: Optional[Any]=None
    is_active: Optional[bool]=None
    expires_at: Optional[Any]=None
    last_used: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomer(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    mobile: Optional[str]=None
    email: Optional[str]=None
    first_name: Optional[str]=None
    middle_name: Optional[str]=None
    last_name: Optional[str]=None
    father_fname: Optional[str]=None
    father_mname: Optional[str]=None
    father_lname: Optional[str]=None
    mother_fname: Optional[str]=None
    mother_mname: Optional[str]=None
    mother_lname: Optional[str]=None
    is_mobile_number_verified: Optional[bool]=None
    is_email_verified: Optional[bool]=None
    gender: Optional[str]=None
    pan: Optional[str]=None
    profession_type: Optional[str]=None
    marital_status: Optional[str]=None
    designation: Optional[str]=None
    sp_mobile_number: Optional[str]=None
    password_hash: Optional[str]=None
    google_id: Optional[str]=None
    facebook_id: Optional[str]=None
    source_from: Optional[str]=None
    utm_source: Optional[str]=None
    utm_medium: Optional[str]=None
    utm_campaign: Optional[str]=None
    utm_channel: Optional[str]=None
    ad_group_id: Optional[str]=None
    campaign_id: Optional[str]=None
    utm_term: Optional[str]=None
    ad: Optional[str]=None
    mt: Optional[str]=None
    adpos: Optional[str]=None
    gad: Optional[str]=None
    gclid: Optional[str]=None
    device_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    mobile: Optional[str]=None
    email: Optional[str]=None
    first_name: Optional[str]=None
    middle_name: Optional[str]=None
    last_name: Optional[str]=None
    father_fname: Optional[str]=None
    father_mname: Optional[str]=None
    father_lname: Optional[str]=None
    mother_fname: Optional[str]=None
    mother_mname: Optional[str]=None
    mother_lname: Optional[str]=None
    is_mobile_number_verified: Optional[bool]=None
    is_email_verified: Optional[bool]=None
    gender: Optional[str]=None
    pan: Optional[str]=None
    profession_type: Optional[str]=None
    marital_status: Optional[str]=None
    designation: Optional[str]=None
    sp_mobile_number: Optional[str]=None
    password_hash: Optional[str]=None
    google_id: Optional[str]=None
    facebook_id: Optional[str]=None
    source_from: Optional[str]=None
    utm_source: Optional[str]=None
    utm_medium: Optional[str]=None
    utm_campaign: Optional[str]=None
    utm_channel: Optional[str]=None
    ad_group_id: Optional[str]=None
    campaign_id: Optional[str]=None
    utm_term: Optional[str]=None
    ad: Optional[str]=None
    mt: Optional[str]=None
    adpos: Optional[str]=None
    gad: Optional[str]=None
    gclid: Optional[str]=None
    device_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCustomerMeta(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    secondary_mobile: Optional[str]=None
    secondary_email: Optional[str]=None
    spouse_name: Optional[str]=None
    expected_retirement_age: Optional[int]=None
    no_of_earning_members: Optional[int]=None
    no_of_family_members: Optional[int]=None
    email_consent: Optional[bool]=None
    notification_consent: Optional[bool]=None
    whatsapp_consent: Optional[bool]=None
    sms_consent: Optional[bool]=None
    profile_picture: Optional[str]=None
    firebase_token: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerMetaId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    secondary_mobile: Optional[str]=None
    secondary_email: Optional[str]=None
    spouse_name: Optional[str]=None
    expected_retirement_age: Optional[int]=None
    no_of_earning_members: Optional[int]=None
    no_of_family_members: Optional[int]=None
    email_consent: Optional[bool]=None
    notification_consent: Optional[bool]=None
    whatsapp_consent: Optional[bool]=None
    sms_consent: Optional[bool]=None
    profile_picture: Optional[str]=None
    firebase_token: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCustomerAddress(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    address_type: Optional[str]=None
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    address_line_3: Optional[str]=None
    pin_code: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    country: Optional[str]=None
    landmark: Optional[str]=None
    property_status: Optional[str]=None
    property_value: Optional[Any]=None
    property_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerAddressId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    address_type: Optional[str]=None
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    address_line_3: Optional[str]=None
    pin_code: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    country: Optional[str]=None
    landmark: Optional[str]=None
    property_status: Optional[str]=None
    property_value: Optional[Any]=None
    property_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCustomerCompany(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[Any]=None
    employment_start_date: Optional[Any]=None
    employment_end_date: Optional[Any]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[Any]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerCompanyId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[Any]=None
    employment_start_date: Optional[Any]=None
    employment_end_date: Optional[Any]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[Any]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCustomerIncome(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    customer_company_id: Optional[str]=None
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[Any]=None
    employment_start_date: Optional[Any]=None
    employment_end_date: Optional[Any]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[Any]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCustomerBankAccount(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    bank_account_name: Optional[str]=None
    account_number: Optional[str]=None
    ifsc: Optional[str]=None
    account_type: Optional[str]=None
    branch: Optional[str]=None
    branch_code: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerIncomeId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    customer_company_id: Optional[str]=None
    income_type: Optional[str]=None
    employee_type: Optional[str]=None
    monthly_income: Optional[Any]=None
    employment_start_date: Optional[Any]=None
    employment_end_date: Optional[Any]=None
    profession: Optional[str]=None
    income_mode: Optional[str]=None
    business_vintage: Optional[str]=None
    business_turnover: Optional[Any]=None
    total_work_exp: Optional[str]=None
    nature_of_business: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerBankAccountId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    bank_account_name: Optional[str]=None
    account_number: Optional[str]=None
    ifsc: Optional[str]=None
    account_type: Optional[str]=None
    branch: Optional[str]=None
    branch_code: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCallLog(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    user_type: Optional[str]=None
    application_type: Optional[str]=None
    user_id: Optional[str]=None
    call_status: Optional[str]=None
    remarks: Optional[str]=None
    call_id: Optional[str]=None
    caller_id: Optional[str]=None
    disposition: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[str]=None

    class Config:
        from_attributes = True



class PutCallLogId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    user_type: Optional[str]=None
    application_type: Optional[str]=None
    user_id: Optional[str]=None
    call_status: Optional[str]=None
    remarks: Optional[str]=None
    call_id: Optional[str]=None
    caller_id: Optional[str]=None
    disposition: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomerActivityLog(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    application_type: Optional[str]=None
    application_id: Optional[str]=None
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    updated_by: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomerActivityLogId(BaseModel):
    id: Optional[str]=None
    customer_id: Optional[str]=None
    application_type: Optional[str]=None
    application_id: Optional[str]=None
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    updated_by: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomerApplication(BaseModel):
    id: Optional[str]=None
    application_id: Optional[str]=None
    external_id: Optional[str]=None
    dsa_id: Optional[str]=None
    customer_id: Optional[str]=None
    product_id: Optional[str]=None
    address_id: Optional[str]=None
    income_id: Optional[str]=None
    applied_loan_amount: Optional[Any]=None
    approved_loan_amount: Optional[Any]=None
    disbursed_loan_amount: Optional[Any]=None
    loan_tenure: Optional[int]=None
    stage: Optional[str]=None
    sub_stage: Optional[str]=None
    status: Optional[str]=None
    claim_status: Optional[str]=None
    sub_status: Optional[str]=None
    status_description: Optional[str]=None
    loan_stage_name: Optional[str]=None
    consent_given_at: Optional[Any]=None
    application_submitted_at: Optional[Any]=None
    bureau_ref_id: Optional[str]=None
    integration_stage: Optional[str]=None
    customer_bank_id: Optional[str]=None
    coapplicant_id: Optional[str]=None
    is_claim_request_exists: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    loan_apac_ref_los_number: Optional[str]=None
    loan_reference_id: Optional[str]=None
    provisional_letter: Optional[str]=None
    ventile_score: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomerApplicationId(BaseModel):
    id: Optional[str]=None
    application_id: Optional[str]=None
    external_id: Optional[str]=None
    dsa_id: Optional[str]=None
    customer_id: Optional[str]=None
    product_id: Optional[str]=None
    address_id: Optional[str]=None
    income_id: Optional[str]=None
    applied_loan_amount: Optional[Any]=None
    approved_loan_amount: Optional[Any]=None
    disbursed_loan_amount: Optional[Any]=None
    loan_tenure: Optional[int]=None
    stage: Optional[str]=None
    sub_stage: Optional[str]=None
    status: Optional[str]=None
    claim_status: Optional[str]=None
    sub_status: Optional[str]=None
    status_description: Optional[str]=None
    loan_stage_name: Optional[str]=None
    consent_given_at: Optional[Any]=None
    application_submitted_at: Optional[Any]=None
    bureau_ref_id: Optional[str]=None
    integration_stage: Optional[str]=None
    customer_bank_id: Optional[str]=None
    coapplicant_id: Optional[str]=None
    is_claim_request_exists: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    loan_apac_ref_los_number: Optional[str]=None
    loan_reference_id: Optional[str]=None
    provisional_letter: Optional[str]=None
    ventile_score: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomerApplicationMeta(BaseModel):
    id: Optional[str]=None
    application_id: Optional[str]=None
    redirect_url: Optional[str]=None
    approved_date: Optional[Any]=None
    disbursed_date: Optional[Any]=None
    irr: Optional[Any]=None
    roi: Optional[Any]=None
    min_offered_roi: Optional[Any]=None
    max_offered_roi: Optional[Any]=None
    min_offered_loan: Optional[Any]=None
    max_offered_loan: Optional[Any]=None
    external_lead_id: Optional[str]=None
    external_transaction_id: Optional[str]=None
    sales_person_id: Optional[str]=None
    bank_branch_id: Optional[str]=None
    processing_fee: Optional[Any]=None
    external_customer_id: Optional[str]=None
    opportunity_id: Optional[str]=None
    offered_loan_tenure: Optional[int]=None
    offered_irr: Optional[Any]=None
    ckyc_transaction_id: Optional[str]=None
    ckyc_search_status: Optional[str]=None
    document_id: Optional[str]=None
    reference_id_1: Optional[str]=None
    reference_id_2: Optional[str]=None
    remarks: Optional[str]=None
    misc_1: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomerApplicationMetaId(BaseModel):
    id: Optional[str]=None
    application_id: Optional[str]=None
    redirect_url: Optional[str]=None
    approved_date: Optional[Any]=None
    disbursed_date: Optional[Any]=None
    irr: Optional[Any]=None
    roi: Optional[Any]=None
    min_offered_roi: Optional[Any]=None
    max_offered_roi: Optional[Any]=None
    min_offered_loan: Optional[Any]=None
    max_offered_loan: Optional[Any]=None
    external_lead_id: Optional[str]=None
    external_transaction_id: Optional[str]=None
    sales_person_id: Optional[str]=None
    bank_branch_id: Optional[str]=None
    processing_fee: Optional[Any]=None
    external_customer_id: Optional[str]=None
    opportunity_id: Optional[str]=None
    offered_loan_tenure: Optional[int]=None
    offered_irr: Optional[Any]=None
    ckyc_transaction_id: Optional[str]=None
    ckyc_search_status: Optional[str]=None
    document_id: Optional[str]=None
    reference_id_1: Optional[str]=None
    reference_id_2: Optional[str]=None
    remarks: Optional[str]=None
    misc_1: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCustomerApplicationActivity(BaseModel):
    id: Optional[str]=None
    application_type: Optional[str]=None
    application_id: Optional[str]=None
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    updated_by: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomerApplicationActivityId(BaseModel):
    id: Optional[str]=None
    application_type: Optional[str]=None
    application_id: Optional[str]=None
    field: Optional[str]=None
    from_value: Optional[str]=None
    to_value: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    updated_by: Optional[str]=None

    class Config:
        from_attributes = True

