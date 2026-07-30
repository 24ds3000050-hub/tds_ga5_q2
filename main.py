from fastapi import FastAPI
from pydantic import BaseModel

# Create the FastAPI application
app = FastAPI()


# Define the format of the incoming JSON request
class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: int
    days_in_actual_month: int
    spec: str


# Create the POST endpoint
@app.post("/proration")
def calculate_proration(request: ProrationRequest):

    # Price difference
    difference = request.new_price - request.old_price

    # Version 1 calculation
    if request.spec == "v1":
        charge = difference * (request.days_remaining / 30)

    # Version 2 calculation
    elif request.spec == "v2":
        charge = difference * (
            request.days_remaining / request.days_in_actual_month
        )

    # Invalid specification
    else:
        return {"error": "Invalid spec. Use 'v1' or 'v2'."}

    # Return JSON response
    return {"charge": charge}