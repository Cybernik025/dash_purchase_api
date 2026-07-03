import os
import requests
from dotenv import load_dotenv
from flask_smorest import abort

load_dotenv()

BASE_URL = os.getenv("SAP_BASE_URL")
API_KEY = os.getenv("SAP_API_KEY")

class PurchaseService:

    @staticmethod
    def get_purchase_id(purchase_id):

        url = f"{BASE_URL}/A_PurchaseOrder('{purchase_id}')"
    
        headers = {
            "APIKey": API_KEY,
            "Accept": "application/json",
            "DataServiceVersion": "2.0"
        }

        response = requests.get(url, headers=headers)

        if response.status_code == 404:
            abort(404, message="Purchase order not found.")

        response.raise_for_status()

        sap = response.json()["d"]

        return {
            "purchaseOrder": sap["PurchaseOrder"],
            "purchaseOrderType": sap["PurchaseOrderType"],
            "purchasingGroup": sap["PurchasingGroup"],
            "purchasingOrganization": sap["PurchasingOrganization"],
            "supplier": sap["Supplier"],
            "companyCode": sap["CompanyCode"],
            "documentCurrency": sap["DocumentCurrency"],
            "createdByUser": sap["CreatedByUser"]
        }