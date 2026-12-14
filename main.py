import os
import requests
from dotenv import load_dotenv


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="DVLA Vehicle API",
    description="Retrieve UK vehicle information using DVLA (Driving Vehicle Licensing Agency).",
    version="1.0.0"
)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

load_dotenv()

DVLA_URL = "https://driver-vehicle-licensing.api.gov.uk/vehicle-enquiry/v1/vehicles"

API_KEY = os.getenv("API_KEY")


class VehicleRequest(BaseModel):
    registration: str = Field(
        min_length=2,
        max_length=10,
        examples=["PE76 NMF"]
    )


@app.get("/")
@limiter.limit("10/minute")
async def root(request: Request):
    return {"message": "Welcome to the DVLA Vehicle API. Use the /vehicle endpoint to retrieve vehicle information."}


@app.post("/vehicle")
@limiter.limit("10/minute")
async def get_vehicle_info(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "make": vehicle.get("make"),
            "colour": vehicle.get("colour"),
            "fuel": vehicle.get("fuelType"),
            "year": vehicle.get("yearOfManufacture"),
            "engine_capacity": vehicle.get("engineCapacity"),
            "co2_emissions": vehicle.get("co2Emissions"),
            "mot_status": vehicle.get("motStatus"),
            "tax_status": vehicle.get("taxStatus")
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )


@app.post("/vehicle/make")
@limiter.limit("10/minute")
async def get_vehicle_make(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "make": vehicle.get("make"),
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError as e:
        print("DVLA STATUS:", response.status_code)
        print("DVLA RESPONSE:", response.text)

        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )


@app.post("/vehicle/colour")
@limiter.limit("10/minute")
async def get_vehicle_colour(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "colour": vehicle.get("colour"),
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )


@app.post("/vehicle/fuel")
@limiter.limit("10/minute")
async def get_vehicle_fuel(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "fuel": vehicle.get("fuelType"),
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )

@app.post("/vehicle/year")
@limiter.limit("10/minute")
async def get_vehicle_year(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "year": vehicle.get("yearOfManufacture"),
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )


@app.post("/vehicle/engine_capacity")
@limiter.limit("10/minute")
async def get_vehicle_engine_capacity(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }
    
    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "engine_capacity": vehicle.get("engineCapacity"),
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )


@app.post("/vehicle/tax_status")
@limiter.limit("10/minute")
async def get_vehicle_tax_status(vehicle_request: VehicleRequest, request: Request):
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
    }

    try:
        response = requests.post(
            DVLA_URL,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        response.raise_for_status()

        vehicle = response.json()

        return {
            "registration": vehicle.get("registrationNumber"),
            "tax_status": vehicle.get("taxStatus"),
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="DVLA request timed out"
        )

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=502,
            detail=f"DVLA API error: {response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to DVLA"
        )

@app.post("/vehicle/euro_emission")
@limiter.limit("10/minute")
async def get_vehicle_emission(vehicle_request: VehicleRequest, request: Request):
        headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

        payload = {
            "registrationNumber": vehicle_request.registration.replace(" ", "").upper()
        }

        try:
            response = requests.post(
                DVLA_URL,
                headers=headers,
                json=payload,
                timeout=15
            )

            if response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail="Vehicle not found"
                )

            response.raise_for_status()

            vehicle = response.json()

            return {
                "registration": vehicle.get("registrationNumber"),
                "vehicle_emission": vehicle.get("euroStatus"),
            }

        except requests.exceptions.Timeout:
            raise HTTPException(
                status_code=504,
                detail="DVLA request timed out"
            )

        except requests.exceptions.HTTPError:
            raise HTTPException(
                status_code=502,
                detail=f"DVLA API error: {response.status_code}"
            )

        except requests.exceptions.RequestException:
            raise HTTPException(
                status_code=502,
                detail="Could not connect to DVLA"
            )



@app.get("/health")
@limiter.limit("10/minute")
async def health_check(request: Request):
    return {"status": "healthy"}

@app.get("/version")
@limiter.limit("10/minute")
async def version_check(request: Request):
    return {"version": "1.0.0"}

@app.get("/credits")
@limiter.limit("10/minute")
async def credits(request: Request):
    return {
        "credits": "This API uses the DVLA Vehicle Enquiry API to retrieve vehicle information. "
                   "All data is provided by the UK Government and is subject to their terms and conditions."
    }