from fastapi import APIRouter, HTTPException
from app.schemas import SearchRequest
from agents.chain import final_chain
from agents.schemas import LuxoraResponse

router = APIRouter(prefix="/api")


@router.post("/search", response_model=LuxoraResponse)
def search_products(payload: SearchRequest):
    print("payload=>", payload)

    try:
        result = final_chain.invoke(
            {
                "question": payload.query,
            }
        )
        print("result", result)
        return result

    except Exception as e:
        import traceback

        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
