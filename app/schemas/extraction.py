

from pydantic import BaseModel, Field
from typing import List, Optional


class PageClassification(BaseModel):
    claim_forms: List[int] = []
    cheque_or_bank_details: List[int] = []
    identity_document: List[int] = []
    itemized_bill: List[int] = []
    discharge_summary: List[int] = []
    prescription: List[int] = []
    investigation_report: List[int] = []
    cash_receipt: List[int] = []
    other: List[int] = []


class IDData(BaseModel):
    patient_name: str = ""
    dob: str = ""
    policy_number: str = ""


class DischargeData(BaseModel):
    diagnosis: str = ""
    admission_date: str = ""
    discharge_date: str = ""
    doctor_name: str = ""


class BillingItem(BaseModel):
    name: str = ""
    quantity: float = 0
    unit_price: float = 0
    total_price: float = 0


class BillingData(BaseModel):
    items: List[BillingItem] = Field(default_factory=list)
    subtotal: Optional[float] = 0
    tax: Optional[float] = 0
    discount: Optional[float] = 0
    total_amount: Optional[float] = 0


class FinalResponse(BaseModel):
    claim_id: str
    id_data: IDData
    discharge_data: DischargeData
    billing_data: BillingData