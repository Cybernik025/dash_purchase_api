from marshmallow import Schema, fields

class ResponseSchema(Schema):
    purchaseOrder = fields.Str()
    purchaseOrderType = fields.Str()
    purchasingGroup = fields.Str()
    purchasingOrganization = fields.Str()
    supplier = fields.Str()
    companyCode = fields.Str()
    documentCurrency = fields.Str()
    createdByUser = fields.Str()