from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id')
async def get_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(raw_data: schemas.PutUsersUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/user_id')
async def delete_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_applications/')
async def get_loan_applications(db: Session = Depends(get_db)):
    try:
        return await service.get_loan_applications(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_applications/loan_id')
async def get_loan_applications_loan_id(loan_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loan_applications_loan_id(db, loan_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loan_applications/')
async def post_loan_applications(raw_data: schemas.PostLoanApplications, db: Session = Depends(get_db)):
    try:
        return await service.post_loan_applications(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loan_applications/loan_id/')
async def put_loan_applications_loan_id(raw_data: schemas.PutLoanApplicationsLoanId, db: Session = Depends(get_db)):
    try:
        return await service.put_loan_applications_loan_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loan_applications/loan_id')
async def delete_loan_applications_loan_id(loan_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loan_applications_loan_id(db, loan_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role/')
async def get_role(db: Session = Depends(get_db)):
    try:
        return await service.get_role(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role/id')
async def get_role_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_role_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/role/')
async def post_role(raw_data: schemas.PostRole, db: Session = Depends(get_db)):
    try:
        return await service.post_role(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/role/id/')
async def put_role_id(raw_data: schemas.PutRoleId, db: Session = Depends(get_db)):
    try:
        return await service.put_role_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/role/id')
async def delete_role_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_role_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user/')
async def get_user(db: Session = Depends(get_db)):
    try:
        return await service.get_user(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user/id')
async def get_user_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user/')
async def post_user(raw_data: schemas.PostUser, db: Session = Depends(get_db)):
    try:
        return await service.post_user(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user/id/')
async def put_user_id(raw_data: schemas.PutUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user/id')
async def delete_user_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_permission/')
async def get_user_permission(db: Session = Depends(get_db)):
    try:
        return await service.get_user_permission(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_permission/id')
async def get_user_permission_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_permission_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_permission/')
async def post_user_permission(raw_data: schemas.PostUserPermission, db: Session = Depends(get_db)):
    try:
        return await service.post_user_permission(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_permission/id/')
async def put_user_permission_id(raw_data: schemas.PutUserPermissionId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_permission_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/api_key/id')
async def delete_api_key_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_api_key_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_permission/id')
async def delete_user_permission_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_permission_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/permission/')
async def get_permission(db: Session = Depends(get_db)):
    try:
        return await service.get_permission(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/permission/id')
async def get_permission_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_permission_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/permission/')
async def post_permission(raw_data: schemas.PostPermission, db: Session = Depends(get_db)):
    try:
        return await service.post_permission(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/permission/id/')
async def put_permission_id(raw_data: schemas.PutPermissionId, db: Session = Depends(get_db)):
    try:
        return await service.put_permission_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/permission/id')
async def delete_permission_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_permission_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role_permission/')
async def get_role_permission(db: Session = Depends(get_db)):
    try:
        return await service.get_role_permission(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role_permission/id')
async def get_role_permission_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_role_permission_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/role_permission/')
async def post_role_permission(raw_data: schemas.PostRolePermission, db: Session = Depends(get_db)):
    try:
        return await service.post_role_permission(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/role_permission/id/')
async def put_role_permission_id(raw_data: schemas.PutRolePermissionId, db: Session = Depends(get_db)):
    try:
        return await service.put_role_permission_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/role_permission/id')
async def delete_role_permission_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_role_permission_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/api_key/')
async def get_api_key(db: Session = Depends(get_db)):
    try:
        return await service.get_api_key(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/api_key/id')
async def get_api_key_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_api_key_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/api_key/')
async def post_api_key(raw_data: schemas.PostApiKey, db: Session = Depends(get_db)):
    try:
        return await service.post_api_key(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/api_key/id/')
async def put_api_key_id(raw_data: schemas.PutApiKeyId, db: Session = Depends(get_db)):
    try:
        return await service.put_api_key_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer/')
async def get_customer(db: Session = Depends(get_db)):
    try:
        return await service.get_customer(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer/id')
async def get_customer_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer/')
async def post_customer(raw_data: schemas.PostCustomer, db: Session = Depends(get_db)):
    try:
        return await service.post_customer(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer/id/')
async def put_customer_id(raw_data: schemas.PutCustomerId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer/id')
async def delete_customer_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_meta/')
async def get_customer_meta(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_meta(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_address/')
async def get_customer_address(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_address(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_meta/id')
async def get_customer_meta_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_meta_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_meta/')
async def post_customer_meta(raw_data: schemas.PostCustomerMeta, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_meta(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_meta/id/')
async def put_customer_meta_id(raw_data: schemas.PutCustomerMetaId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_meta_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_meta/id')
async def delete_customer_meta_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_meta_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_address/id')
async def get_customer_address_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_address_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_address/')
async def post_customer_address(raw_data: schemas.PostCustomerAddress, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_address(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_address/id/')
async def put_customer_address_id(raw_data: schemas.PutCustomerAddressId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_address_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_address/id')
async def delete_customer_address_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_address_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_company/')
async def get_customer_company(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_company(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_company/id')
async def get_customer_company_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_company_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_company/')
async def post_customer_company(raw_data: schemas.PostCustomerCompany, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_company(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_company/id/')
async def put_customer_company_id(raw_data: schemas.PutCustomerCompanyId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_company_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_company/id')
async def delete_customer_company_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_company_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_income/')
async def get_customer_income(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_income(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_income/id')
async def get_customer_income_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_income_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_income/')
async def post_customer_income(raw_data: schemas.PostCustomerIncome, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_income(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_bank_account/')
async def post_customer_bank_account(raw_data: schemas.PostCustomerBankAccount, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_bank_account(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_income/id/')
async def put_customer_income_id(raw_data: schemas.PutCustomerIncomeId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_income_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_income/id')
async def delete_customer_income_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_income_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_bank_account/')
async def get_customer_bank_account(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_bank_account(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_bank_account/id')
async def get_customer_bank_account_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_bank_account_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_bank_account/id/')
async def put_customer_bank_account_id(raw_data: schemas.PutCustomerBankAccountId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_bank_account_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_bank_account/id')
async def delete_customer_bank_account_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_bank_account_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/call_log/')
async def get_call_log(db: Session = Depends(get_db)):
    try:
        return await service.get_call_log(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/call_log/id')
async def get_call_log_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_call_log_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/call_log/')
async def post_call_log(raw_data: schemas.PostCallLog, db: Session = Depends(get_db)):
    try:
        return await service.post_call_log(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/call_log/id/')
async def put_call_log_id(raw_data: schemas.PutCallLogId, db: Session = Depends(get_db)):
    try:
        return await service.put_call_log_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/call_log/id')
async def delete_call_log_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_call_log_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_activity_log/')
async def get_customer_activity_log(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_activity_log(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_activity_log/id')
async def get_customer_activity_log_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_activity_log_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_activity_log/')
async def post_customer_activity_log(raw_data: schemas.PostCustomerActivityLog, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_activity_log(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_activity_log/id/')
async def put_customer_activity_log_id(raw_data: schemas.PutCustomerActivityLogId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_activity_log_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_activity_log/id')
async def delete_customer_activity_log_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_activity_log_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_application/')
async def get_customer_application(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_application(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_application/id')
async def get_customer_application_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_application_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_application/')
async def post_customer_application(raw_data: schemas.PostCustomerApplication, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_application(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_application/id/')
async def put_customer_application_id(raw_data: schemas.PutCustomerApplicationId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_application_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_application/id')
async def delete_customer_application_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_application_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_application_meta/')
async def get_customer_application_meta(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_application_meta(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_application_meta/id')
async def get_customer_application_meta_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_application_meta_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_application_meta/')
async def post_customer_application_meta(raw_data: schemas.PostCustomerApplicationMeta, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_application_meta(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_application_meta/id/')
async def put_customer_application_meta_id(raw_data: schemas.PutCustomerApplicationMetaId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_application_meta_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_application_meta/id')
async def delete_customer_application_meta_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_application_meta_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_application_activity/')
async def get_customer_application_activity(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_application_activity(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_application_activity/id')
async def get_customer_application_activity_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_application_activity_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_application_activity/')
async def post_customer_application_activity(raw_data: schemas.PostCustomerApplicationActivity, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_application_activity(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_application_activity/id/')
async def put_customer_application_activity_id(raw_data: schemas.PutCustomerApplicationActivityId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_application_activity_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_application_activity/id')
async def delete_customer_application_activity_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_application_activity_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

