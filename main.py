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
from fastapi.middleware.cors import CORSMiddleware

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="DVLA Vehicle API",
    description="Retrieve UK vehicle information using DVLA (Driving Vehicle Licensing Agency).",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://car-look-up-dvla.vercel.app",
        "https://car-look-up-dvla-lnlcvf44w-ibrahimu5664-8658s-projects.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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
    return {"message": "Running: CarLookUP (Version 2.10): Credits: DVLA for the API, Ibrahim for the website."}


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


@app.post("/vehicle/euro_status")
@limiter.limit("10/minute")
async def get_euro_status(vehicle_request: VehicleRequest, request: Request):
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
            "euro_status": vehicle.get("euroStatus"),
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

@app.post("/vehicle/emission")
@limiter.limit("10/minute")
async def get_emission(vehicle_request: VehicleRequest, request: Request):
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
            "CO2 emission": vehicle.get("co2Emissions"),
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

