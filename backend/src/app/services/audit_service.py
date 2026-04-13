"""No-op audit service stub.

The template ships without a persistent audit log. Call signatures are kept so
that auth/users/roles endpoints remain untouched, but writes are dropped. Wire
up a real backing store (new model + migration) per project when audit trails
become a requirement.
"""
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession


class _NoOpAuditService:
    async def log_user_action(
        self,
        db: AsyncSession,
        *,
        actor_id: Any,
        action: str,
        target: Any = None,
        details: dict | None = None,
    ) -> None:
        return None

    async def log_role_action(
        self,
        db: AsyncSession,
        *,
        actor_id: Any,
        action: str,
        target: Any = None,
        details: dict | None = None,
    ) -> None:
        return None


audit_service = _NoOpAuditService()
