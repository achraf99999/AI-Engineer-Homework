from fastapi import APIRouter, HTTPException
from app.models.domain import DomainRequest, DomainResponse
from app.services.generator import generate_domains as generate
from app.utils.safety_filter import filter_request

router = APIRouter()

@router.post("/generate-domains", response_model=DomainResponse)
async def generate_domains(request: DomainRequest):
    safety_result = filter_request(request.business_description)
    if safety_result:
        return DomainResponse(**safety_result)
    
    try:
        domains = await generate(request.business_description)
        suggestions = [{"domain": d, "confidence": calculate_confidence(d)} for d in domains]
        
        return DomainResponse(
            suggestions=suggestions,
            status="success"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))