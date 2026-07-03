# Purchase Order Information Service

A lightweight Flask middleware API that sits between a FlutterFlow front end and an SAP OData API. It receives a purchase order lookup request from the front end, fetches the purchase order details from SAP, and returns a simplified JSON response.

## How it works

```
FlutterFlow (front end)
        │  GET /purchase/<purchase_id>
        ▼
   Flask app (this service)
        │  GET {SAP_BASE_URL}/A_PurchaseOrder('<purchase_id>')
        ▼
   SAP OData API (sandbox)
        │  JSON response
        ▼
   Flask app maps/simplifies fields
        │  JSON response
        ▼
FlutterFlow (front end)
```

## Tech stack

- **Flask** – web framework
- **flask-smorest** – blueprints, request/response schema validation, and auto-generated OpenAPI docs
- **marshmallow** – response schema definitions
- **python-dotenv** – loads SAP credentials from a local `.env` file
- **requests** – calls the SAP OData API
- **Docker** – containerized for deployment to Google Cloud

## Project structure

```
dash_app/
├── app.py                     # App factory, registers the Purchases blueprint
├── resources/
│   └── purchase.py            # Blueprint + route: GET /purchase/<purchase_id>
├── services/
│   └── purchaseService.py     # Calls SAP OData API, maps response fields
├── schemas.py                 # marshmallow ResponseSchema
├── requirements.txt
├── Dockerfile
├── .env                       # SAP_BASE_URL, SAP_API_KEY (not committed)
└── .gitignore / .dockerignore
```

## API Reference

### `GET /purchase/<purchase_id>`

Fetches purchase order details from SAP by purchase order ID.

**Path parameter**

| Name | Type | Description |
|---|---|---|
| `purchase_id` | string | The SAP purchase order number |

**Success response** — `200 OK`

```json
{
  "purchaseOrder": "45000001234",
  "purchaseOrderType": "NB",
  "purchasingGroup": "001",
  "purchasingOrganization": "1000",
  "supplier": "100001",
  "companyCode": "1000",
  "documentCurrency": "GBP",
  "createdByUser": "JDOE"
}
```

**Error response** — `404 Not Found`

Returned when SAP has no matching purchase order.

```json
{
  "code": 404,
  "status": "Not Found",
  "message": "Purchase order not found."
}
```

Any other non-2xx response from SAP is propagated via `raise_for_status()`.

### Interactive API docs

Because the app uses flask-smorest, an OpenAPI 3.0 spec is auto-generated and served at:

```
/openapi.json
```

## Environment variables

Create a `.env` file in the project root (not committed to version control):

```
SAP_BASE_URL=https://<your-sap-sandbox-host>/sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV
SAP_API_KEY=<your-sap-sandbox-api-key>
```

| Variable | Description |
|---|---|
| `SAP_BASE_URL` | Base URL of the SAP OData Purchase Order API (sandbox) |
| `SAP_API_KEY` | API key sent as the `APIKey` header on each request to SAP |

## Running locally

1. Create and activate a virtual environment:
   ```bash
   python -m venv dash_env
   source dash_env/bin/activate   # Windows: dash_env\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your `.env` file (see above).
4. Run the app:
   ```bash
   python app.py
   ```
   The API will be available at `http://localhost:5000`.

## Running with Docker

```bash
docker build -t purchase-info-service .
docker run -p 5000:5000 --env-file .env purchase-info-service
```

## Deployment

This service is intended for deployment to **Google Cloud** (e.g. Cloud Run). Once containerized:

```bash
gcloud run deploy purchase-info-service \
  --source . \
  --set-env-vars SAP_BASE_URL=<value> \
  --set-secrets SAP_API_KEY=<secret-name>:latest \
  --region <your-region>
```

Prefer Secret Manager over plain env vars for `SAP_API_KEY` in production.

## Known Limitations

- Uses the SAP Sandbox OData API for testing and demonstration purposes; not connected to a production SAP system.
- The API does not currently implement authentication or authorization for its endpoints.
- No persistent database is used, as purchase order information is retrieved directly from the SAP API.
- Automated unit and integration tests have not been implemented.
