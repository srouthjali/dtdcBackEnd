from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import branch, user, customer, paymentmethod, branchrate,customerNote,invoice
app = FastAPI()

app.include_router(branch.router, prefix="/branches", tags=["Branches"])
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(customer.router, prefix="/customers", tags=["Customers"])
app.include_router(paymentmethod.router, prefix="/paymentmethods", tags=["PaymentMethods"])
app.include_router(branchrate.router, prefix="/branchrates", tags=["BranchRates"])
app.include_router(customerNote.router, prefix="/customerNotes", tags=["customerNotes"])
app.include_router(invoice.router, prefix="/invoices", tags=["invoices"])

# Define the origins that are allowed to make requests
origins = [
    "http://localhost",
    "http://localhost:8081",
    "http://localhost:3000", # Example frontend origin (e.g., React, Vue app)
    "https://yourfrontenddomain.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods (GET, POST, PUT, DELETE, etc)
    allow_headers=["*"], # Allows all headers
)
@app.get("/")
def root():
    return {"message": "DTDC Backend Running"}
