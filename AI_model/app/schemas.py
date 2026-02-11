from pydantic import BaseModel
from datetime import datetime

class InvoiceData(BaseModel):
    invoice_id: int
    amount_total: float
    invoice_date: datetime
    create_date: datetime
    vendor_id: int
    vendor_create_date: datetime
