from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    password = Column(String, primary_key=False )
    role = Column(String, primary_key=False )


class LoanApplications(Base):
    __tablename__ = 'loan_applications'
    loan_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    loan_amount = Column(String, primary_key=False )
    purpose = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )


class Role(Base):
    __tablename__ = 'role'
    id = Column(String, primary_key=True )
    name = Column(String, primary_key=False )
    alias = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class User(Base):
    __tablename__ = 'user'
    id = Column(String, primary_key=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    role_id = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    avatar = Column(String, primary_key=False )
    bio = Column(String, primary_key=False )
    email_notifications = Column(Boolean, primary_key=False )
    push_notifications = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    last_login = Column(Time, primary_key=False )
    reset_token = Column(String, primary_key=False )
    reset_token_expiry = Column(Time, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    email_verified = Column(Boolean, primary_key=False )
    email_verification_token = Column(String, primary_key=False )
    email_verification_expiry = Column(Time, primary_key=False )


class UserPermission(Base):
    __tablename__ = 'user_permission'
    id = Column(String, primary_key=True )
    user_id = Column(String, primary_key=False )
    permission_id = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )


class Permission(Base):
    __tablename__ = 'permission'
    id = Column(String, primary_key=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    resource = Column(String, primary_key=False )
    action = Column(String, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class RolePermission(Base):
    __tablename__ = 'role_permission'
    id = Column(String, primary_key=True )
    role_id = Column(String, primary_key=False )
    permission_id = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )


class ApiKey(Base):
    __tablename__ = 'api_key'
    id = Column(String, primary_key=True )
    name = Column(String, primary_key=False )
    key = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    permissions = Column(JSON, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    expires_at = Column(Time, primary_key=False )
    last_used = Column(Time, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    created_by = Column(String, primary_key=False )


class Customer(Base):
    __tablename__ = 'customer'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    mobile = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    middle_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    father_fname = Column(String, primary_key=False )
    father_mname = Column(String, primary_key=False )
    father_lname = Column(String, primary_key=False )
    mother_fname = Column(String, primary_key=False )
    mother_mname = Column(String, primary_key=False )
    mother_lname = Column(String, primary_key=False )
    is_mobile_number_verified = Column(Boolean, primary_key=False )
    is_email_verified = Column(Boolean, primary_key=False )
    gender = Column(String, primary_key=False )
    pan = Column(String, primary_key=False )
    profession_type = Column(String, primary_key=False )
    marital_status = Column(String, primary_key=False )
    designation = Column(String, primary_key=False )
    sp_mobile_number = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    google_id = Column(String, primary_key=False )
    facebook_id = Column(String, primary_key=False )
    source_from = Column(String, primary_key=False )
    utm_source = Column(String, primary_key=False )
    utm_medium = Column(String, primary_key=False )
    utm_campaign = Column(String, primary_key=False )
    utm_channel = Column(String, primary_key=False )
    ad_group_id = Column(String, primary_key=False )
    campaign_id = Column(String, primary_key=False )
    utm_term = Column(String, primary_key=False )
    ad = Column(String, primary_key=False )
    mt = Column(String, primary_key=False )
    adpos = Column(String, primary_key=False )
    gad = Column(String, primary_key=False )
    gclid = Column(String, primary_key=False )
    device_type = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CustomerMeta(Base):
    __tablename__ = 'customer_meta'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    secondary_mobile = Column(String, primary_key=False )
    secondary_email = Column(String, primary_key=False )
    spouse_name = Column(String, primary_key=False )
    expected_retirement_age = Column(Integer, primary_key=False )
    no_of_earning_members = Column(Integer, primary_key=False )
    no_of_family_members = Column(Integer, primary_key=False )
    email_consent = Column(Boolean, primary_key=False )
    notification_consent = Column(Boolean, primary_key=False )
    whatsapp_consent = Column(Boolean, primary_key=False )
    sms_consent = Column(Boolean, primary_key=False )
    profile_picture = Column(String, primary_key=False )
    firebase_token = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CustomerAddress(Base):
    __tablename__ = 'customer_address'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    address_type = Column(String, primary_key=False )
    address_line_1 = Column(String, primary_key=False )
    address_line_2 = Column(String, primary_key=False )
    address_line_3 = Column(String, primary_key=False )
    pin_code = Column(String, primary_key=False )
    city = Column(String, primary_key=False )
    state = Column(String, primary_key=False )
    country = Column(String, primary_key=False )
    landmark = Column(String, primary_key=False )
    property_status = Column(String, primary_key=False )
    property_value = Column(String, primary_key=False )
    property_type = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CustomerCompany(Base):
    __tablename__ = 'customer_company'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    income_type = Column(String, primary_key=False )
    employee_type = Column(String, primary_key=False )
    monthly_income = Column(String, primary_key=False )
    employment_start_date = Column(Time, primary_key=False )
    employment_end_date = Column(Time, primary_key=False )
    profession = Column(String, primary_key=False )
    income_mode = Column(String, primary_key=False )
    business_vintage = Column(String, primary_key=False )
    business_turnover = Column(String, primary_key=False )
    total_work_exp = Column(String, primary_key=False )
    nature_of_business = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CustomerIncome(Base):
    __tablename__ = 'customer_income'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    customer_company_id = Column(String, primary_key=False )
    income_type = Column(String, primary_key=False )
    employee_type = Column(String, primary_key=False )
    monthly_income = Column(String, primary_key=False )
    employment_start_date = Column(Time, primary_key=False )
    employment_end_date = Column(Time, primary_key=False )
    profession = Column(String, primary_key=False )
    income_mode = Column(String, primary_key=False )
    business_vintage = Column(String, primary_key=False )
    business_turnover = Column(String, primary_key=False )
    total_work_exp = Column(String, primary_key=False )
    nature_of_business = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CustomerBankAccount(Base):
    __tablename__ = 'customer_bank_account'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    bank_account_name = Column(String, primary_key=False )
    account_number = Column(String, primary_key=False )
    ifsc = Column(String, primary_key=False )
    account_type = Column(String, primary_key=False )
    branch = Column(String, primary_key=False )
    branch_code = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CallLog(Base):
    __tablename__ = 'call_log'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    user_type = Column(String, primary_key=False )
    application_type = Column(String, primary_key=False )
    user_id = Column(String, primary_key=False )
    call_status = Column(String, primary_key=False )
    remarks = Column(String, primary_key=False )
    call_id = Column(String, primary_key=False )
    caller_id = Column(String, primary_key=False )
    disposition = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    created_by = Column(String, primary_key=False )


class CustomerActivityLog(Base):
    __tablename__ = 'customer_activity_log'
    id = Column(String, primary_key=True )
    customer_id = Column(String, primary_key=False )
    application_type = Column(String, primary_key=False )
    application_id = Column(String, primary_key=False )
    field = Column(String, primary_key=False )
    from_value = Column(String, primary_key=False )
    to_value = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    updated_by = Column(String, primary_key=False )


class CustomerApplication(Base):
    __tablename__ = 'customer_application'
    id = Column(String, primary_key=True )
    application_id = Column(String, primary_key=False )
    external_id = Column(String, primary_key=False )
    dsa_id = Column(String, primary_key=False )
    customer_id = Column(String, primary_key=False )
    product_id = Column(String, primary_key=False )
    address_id = Column(String, primary_key=False )
    income_id = Column(String, primary_key=False )
    applied_loan_amount = Column(String, primary_key=False )
    approved_loan_amount = Column(String, primary_key=False )
    disbursed_loan_amount = Column(String, primary_key=False )
    loan_tenure = Column(Integer, primary_key=False )
    stage = Column(String, primary_key=False )
    sub_stage = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    claim_status = Column(String, primary_key=False )
    sub_status = Column(String, primary_key=False )
    status_description = Column(String, primary_key=False )
    loan_stage_name = Column(String, primary_key=False )
    consent_given_at = Column(Time, primary_key=False )
    application_submitted_at = Column(Time, primary_key=False )
    bureau_ref_id = Column(String, primary_key=False )
    integration_stage = Column(String, primary_key=False )
    customer_bank_id = Column(String, primary_key=False )
    coapplicant_id = Column(String, primary_key=False )
    is_claim_request_exists = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    loan_apac_ref_los_number = Column(String, primary_key=False )
    loan_reference_id = Column(String, primary_key=False )
    provisional_letter = Column(String, primary_key=False )
    ventile_score = Column(String, primary_key=False )


class CustomerApplicationMeta(Base):
    __tablename__ = 'customer_application_meta'
    id = Column(String, primary_key=True )
    application_id = Column(String, primary_key=False )
    redirect_url = Column(String, primary_key=False )
    approved_date = Column(Time, primary_key=False )
    disbursed_date = Column(Time, primary_key=False )
    irr = Column(String, primary_key=False )
    roi = Column(String, primary_key=False )
    min_offered_roi = Column(String, primary_key=False )
    max_offered_roi = Column(String, primary_key=False )
    min_offered_loan = Column(String, primary_key=False )
    max_offered_loan = Column(String, primary_key=False )
    external_lead_id = Column(String, primary_key=False )
    external_transaction_id = Column(String, primary_key=False )
    sales_person_id = Column(String, primary_key=False )
    bank_branch_id = Column(String, primary_key=False )
    processing_fee = Column(String, primary_key=False )
    external_customer_id = Column(String, primary_key=False )
    opportunity_id = Column(String, primary_key=False )
    offered_loan_tenure = Column(Integer, primary_key=False )
    offered_irr = Column(String, primary_key=False )
    ckyc_transaction_id = Column(String, primary_key=False )
    ckyc_search_status = Column(String, primary_key=False )
    document_id = Column(String, primary_key=False )
    reference_id_1 = Column(String, primary_key=False )
    reference_id_2 = Column(String, primary_key=False )
    remarks = Column(String, primary_key=False )
    misc_1 = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class CustomerApplicationActivity(Base):
    __tablename__ = 'customer_application_activity'
    id = Column(String, primary_key=True )
    application_type = Column(String, primary_key=False )
    application_id = Column(String, primary_key=False )
    field = Column(String, primary_key=False )
    from_value = Column(String, primary_key=False )
    to_value = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    updated_by = Column(String, primary_key=False )


