from fastapi import APIRouter, HTTPException, Query

from app.agent_tools import call_tool, list_tools
from app.agent_audit import agent_audit_store
from app.alerting import alert_event_store
from app.config import Settings


router = APIRouter(prefix="/api/v1/agent", tags=["agent-tools"])


# 返回控制台所需的 Agent 能力摘要；不执行外部模型请求，也不暴露 API Key。
@router.get("/status")
def agent_status() -> dict[str, object]:
    settings = Settings.from_env()
    open_alerts = alert_event_store.list_events(include_resolved=False)
    return {
        "configured": bool(settings.model_api_key.strip()),
        "model": settings.model_name,
        "protocol": "responses",
        "tool_count": len(list_tools()),
        "open_alert_count": len(open_alerts),
        "boundary": {
            "read_only": True,
            "arbitrary_command_execution": False,
            "human_approval": True,
        },
    }


# 暴露工具契约和固定只读调用入口，不提供任意 Shell 或 URL 执行能力。
@router.get("/tools")
def tool_catalog() -> dict[str, object]:
    return {
        "items": list_tools(),
        "boundary": {"read_only": True, "arbitrary_command_execution": False, "human_approval": True},
    }


@router.get("/tools/{tool_name}")
def invoke_tool(tool_name: str, limit: int = Query(default=10, ge=1, le=20)) -> dict[str, object]:
    try:
        return call_tool(tool_name, limit=limit)
    except KeyError:
        raise HTTPException(status_code=404, detail={"code": "tool_not_found"})
    except ValueError as exc:
        raise HTTPException(status_code=422, detail={"code": "invalid_tool_arguments", "message": str(exc)})


@router.get("/audit")
def audit_events(limit: int = Query(default=20, ge=1, le=20)) -> dict[str, object]:
    return {"items": agent_audit_store.list_events(limit)}
