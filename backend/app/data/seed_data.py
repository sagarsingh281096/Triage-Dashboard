"""
Seed data for message initialization.

Contains 8 sample customer support messages covering different categories:
1. Billing issue
2. Login/Account problem
3. Angry complaint
4. Feature request
5. Technical bug
6. Refund request
7. Security concern
8. General question
"""

from datetime import datetime
from app.models import Message, MessageStatus


def get_seed_messages() -> list[Message]:
    """Get list of seed messages.

    Returns:
        List of Message objects representing sample customer issues
    """
    return [
        Message(
            id="msg_001",
            customer_name="Rahul Sharma",
            email="rahul@example.com",
            text="I was charged twice this month and nobody is responding. Please refund immediately.",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 10, 30, 0),
            updated_at=datetime(2026, 6, 20, 10, 30, 0),
        ),
        Message(
            id="msg_002",
            customer_name="Sarah Johnson",
            email="sarah.j@company.com",
            text="I can't login to my account. It says my password is wrong but I'm 100% sure it's correct. Please help!",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 11, 15, 0),
            updated_at=datetime(2026, 6, 20, 11, 15, 0),
        ),
        Message(
            id="msg_003",
            customer_name="Michael Brown",
            email="mbrown@email.com",
            text="This product is absolute garbage! I've wasted my money and time. Your support team is useless! This is unacceptable!!!",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 12, 0, 0),
            updated_at=datetime(2026, 6, 20, 12, 0, 0),
        ),
        Message(
            id="msg_004",
            customer_name="Emma Davis",
            email="emma.davis@tech.com",
            text="Would it be possible to add a dark mode theme to the application? Many users have requested this feature.",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 13, 45, 0),
            updated_at=datetime(2026, 6, 20, 13, 45, 0),
        ),
        Message(
            id="msg_005",
            customer_name="Alex Chen",
            email="alex.chen@mail.com",
            text="I'm getting an error 503 whenever I try to export my data as CSV. This has been happening for 3 days. Can you fix this?",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 14, 20, 0),
            updated_at=datetime(2026, 6, 20, 14, 20, 0),
        ),
        Message(
            id="msg_006",
            customer_name="Priya Patel",
            email="priya.patel@business.com",
            text="I purchased the premium subscription by mistake. I need a full refund for the $99 charge from today. Please process this urgently.",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 15, 30, 0),
            updated_at=datetime(2026, 6, 20, 15, 30, 0),
        ),
        Message(
            id="msg_007",
            customer_name="David Martinez",
            email="d.martinez@secure.com",
            text="I noticed suspicious login activity on my account from an IP address I don't recognize. I think someone may have compromised my account. What should I do immediately?",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 16, 10, 0),
            updated_at=datetime(2026, 6, 20, 16, 10, 0),
        ),
        Message(
            id="msg_008",
            customer_name="Lisa Anderson",
            email="lisa.anderson@example.com",
            text="Hi, I have a quick question about the billing cycle. When does my subscription renew?",
            status=MessageStatus.PENDING,
            created_at=datetime(2026, 6, 20, 17, 0, 0),
            updated_at=datetime(2026, 6, 20, 17, 0, 0),
        ),
    ]
