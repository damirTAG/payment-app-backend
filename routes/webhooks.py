import stripe
from fastapi import APIRouter, Request, Depends, HTTPException
from sqlalchemy.orm import Session
from repo.database import get_db
from config.settings import settings
from services.stripe_service import StripeService

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/stripe")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload.decode("utf-8"), sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")

    if event["type"] == "payment_intent.succeeded":
        payment_intent = event["data"]["object"]
        StripeService.handle_payment_succeeded(payment_intent["id"], db)

    elif event["type"] == "payment_intent.payment_failed":
        payment_intent = event["data"]["object"]
        StripeService.handle_payment_failed(payment_intent["id"], db)

    return {"status": "success"}
