
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.services.rag_service import generate_answer
from app.database import get_db
from app.models import Conversation, Message
from app.schemas import MessageCreate

router = APIRouter(
    prefix="/api/conversations",
    tags=["Messages"]
)


@router.post("/{conversation_id}/chat")
def chat_with_ai(
    conversation_id: int,
    data: MessageCreate,
    db: Session = Depends(get_db)
):
    # Check conversation
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    question = data.content.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:
        # Automatically update conversation title
        if conversation.title == "New Conversation":
            conversation.title = question[:50]

        # Save customer message
        user_message = Message(
            conversation_id=conversation_id,
            role="user",
            content=question
        )

        db.add(user_message)
        db.commit()
        db.refresh(user_message)

        # Generate AI response
        result = generate_answer(question)

        # Save assistant message
        assistant_message = Message(
            conversation_id=conversation_id,
            role="assistant",
            content=result["answer"]
        )

        db.add(assistant_message)
        db.commit()
        db.refresh(assistant_message)

        return {
            "success": True,
            "conversation_id": conversation_id,
            "answer": result["answer"],
            "sources": result["sources"],
            "user_message_id": user_message.id,
            "assistant_message_id": assistant_message.id
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"AI response failed: {str(e)}"
        )
