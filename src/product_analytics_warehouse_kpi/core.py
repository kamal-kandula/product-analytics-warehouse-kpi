from __future__ import annotations
from collections import defaultdict
from typing import Any

def validate_records(records: list[dict[str,Any]]) -> list[str]:
    if not isinstance(records,list): return ["records must be a list"]
    return [f"record[{i}] must be an object" for i,r in enumerate(records) if not isinstance(r,dict)]
def analyze(records: list[dict[str,Any]]) -> dict[str,Any]:
    users=set(); sessions=set(); converted=set(); revenue=0.0; events=defaultdict(int)
    for r in records:
        user=r.get("user_id"); session=r.get("session_id"); event=str(r.get("event_name","unknown"))
        if user: users.add(user)
        if session: sessions.add(session)
        events[event]+=1
        if event in {"purchase","conversion"}:
            if user: converted.add(user)
            revenue+=float(r.get("revenue",0))
    return {"active_users":len(users),"sessions":len(sessions),"converted_users":len(converted),"conversion_rate":round(len(converted)/len(users),4) if users else 0.0,"revenue":round(revenue,2),"events_by_name":dict(sorted(events.items()))}

