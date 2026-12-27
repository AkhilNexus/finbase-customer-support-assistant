
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# Create conversation request
class ConversationCreate(BaseModel):
    customer_id: Optional[str] = None
    title: Optional[str] = "New Conversation"


# Message request
class MessageCreate(BaseModel):
    content: str


# Message response
class MessageResponse(BaseModel):
    id: int
    conversation_id: int
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


# Conversation response
class ConversationResponse(BaseModel):
    id: int
    customer_id: Optional[str]
    title: str
    created_at: datetime

    class Config:
        from_attributes = True


# Conversation with messages
class ConversationDetail(BaseModel):
    id: int
    customer_id: Optional[str]
    title: str
    created_at: datetime
    messages: List[MessageResponse]

    class Config:
        from_attributes = True
