import uuid
from fastapi import APIRouter, status, HTTPException
from app.schema import IssueCreate, IssueStatus, IssueUpdate, IssueOut
from app.storage import load_issues, save_issues

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])

@router.get("/", response_model=list[IssueOut])
async def get_issues():
    """Return all issues"""
    issues = load_issues()
    return issues

@router.post("/", response_model=IssueOut, 
status_code=status.HTTP_201_CREATED)
async def create_issue(payload: IssueCreate):
    """Create a new issue"""
    issues = load_issues()
    new_issues = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "status": IssueStatus.open,
    }
    issues.append(new_issues)
    save_issues(issues)
    return new_issues


@router.get("/{issue_id}", response_model=IssueOut)
async def get_issue(issue_id: str):
    """Return a specific issue"""
    issues = load_issues()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")

@router.put("/{issue_id}", response_model=IssueOut)
async def update_issue(issue_id: str, payload: IssueUpdate):
    """Update a specific issue"""
    issues = load_issues()
    for issue in issues:
        if issue["id"] == issue_id:
            update_issue = issue.copy()
            if payload.title is not None:
                update_issue["title"] = payload.title
            if payload.description is not None:
                update_issue["description"] = payload.description
            if payload.priority is not None:
                update_issue["priority"] = payload.priority
            if payload.status is not None:
                update_issue["status"] = payload.status
            issue.update(payload.model_dump())
            save_issues(issues)
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_issue(issue_id: str):
    """Delete a specific issue"""
    issues = load_issues()
    for issue in issues:
        if issue["id"] == issue_id:
            issues.remove(issue)
            save_issues(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")