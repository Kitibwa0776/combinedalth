from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from projects.models import Project
from reports.models import Report
from compliance.models import ComplianceResult, RuleResult
from workspace.models import HelpArticle, Notification, UserPreference


class Command(BaseCommand):
    help = "Seed demo data for the integrated Aletheia system"

    def handle(self, *args, **options):
        User = get_user_model()
        users = [
            {
                "email": "2300810607@std.kyu.ac.ug",
                "username": "admin",
                "first_name": "Admin",
                "last_name": "User",
                "role": "admin",
                "company": "Aletheia AI",
            },
            {
                "email": "officer@mining.ug",
                "username": "officer",
                "first_name": "Compliance",
                "last_name": "Officer",
                "role": "compliance_officer",
                "company": "Uganda Mining Corp",
            },
            {
                "email": "manager@mining.ug",
                "username": "manager",
                "first_name": "Project",
                "last_name": "Manager",
                "role": "project_manager",
                "company": "East Africa Minerals",
            },
            {
                "email": "auditor@mining.ug",
                "username": "auditor",
                "first_name": "External",
                "last_name": "Auditor",
                "role": "auditor",
                "company": "Regional Audit Partners",
            },
        ]
        created_users = {}
        for payload in users:
            user, created = User.objects.get_or_create(
                email=payload["email"],
                defaults=payload,
            )
            if created:
                user.set_password("Password123!")
                if payload["role"] == "admin":
                    user.is_staff = True
                    user.is_superuser = True
                user.save()
            created_users[payload["email"]] = user
            UserPreference.objects.get_or_create(user=user)

        projects = [
            {
                "project_code": "PRJ-001",
                "name": "Karamoja Gold Mine",
                "company": "Uganda Mining Corp",
                "location": "Moroto, Uganda",
                "phase": "Exploration",
                "mineral_type": "Gold",
                "status": "Compliant",
                "risk_level": "Low",
                "compliance_score": 87,
                "pending_actions": 2,
                "summary": "Active exploration project with strong documentation coverage and timely report submissions.",
                "key_findings": [
                    "Environmental baseline report submitted",
                    "Site mapping records are complete",
                    "Quarterly compliance review passed",
                ],
                "owner": created_users["officer@mining.ug"],
            },
            {
                "project_code": "PRJ-002",
                "name": "Tororo Phosphate Project",
                "company": "East Africa Minerals",
                "location": "Tororo, Uganda",
                "phase": "Feasibility",
                "mineral_type": "Phosphate",
                "status": "Needs Review",
                "risk_level": "Medium",
                "compliance_score": 65,
                "pending_actions": 5,
                "summary": "The project is progressing, but several compliance documents need revision before approval.",
                "key_findings": [
                    "Community engagement log missing signatures",
                    "One land access document is outdated",
                    "Waste handling checklist needs re-submission",
                ],
                "owner": created_users["manager@mining.ug"],
            },
            {
                "project_code": "PRJ-003",
                "name": "Kilembe Copper Mine",
                "company": "Uganda Copper Ltd",
                "location": "Kasese, Uganda",
                "phase": "Development",
                "mineral_type": "Copper",
                "status": "Critical",
                "risk_level": "High",
                "compliance_score": 48,
                "pending_actions": 9,
                "summary": "This project requires urgent follow-up due to low compliance score and unresolved action points.",
                "key_findings": [
                    "Health and safety evidence incomplete",
                    "Drill site records not fully uploaded",
                    "Inspection response overdue",
                ],
                "owner": created_users["2300810607@std.kyu.ac.ug"],
            },
            {
                "project_code": "PRJ-004",
                "name": "Hoima Limestone Block",
                "company": "Nile Extractives",
                "location": "Hoima, Uganda",
                "phase": "Licensing",
                "mineral_type": "Limestone",
                "status": "In Progress",
                "risk_level": "Medium",
                "compliance_score": 74,
                "pending_actions": 3,
                "summary": "Licensing package is close to completion with only a few regulatory clarifications remaining.",
                "key_findings": [
                    "Geological summary accepted",
                    "Permit history tracked correctly",
                    "Transport plan needs clarification",
                ],
                "owner": created_users["auditor@mining.ug"],
            },
        ]
        project_objects = []
        for payload in projects:
            project, _ = Project.objects.update_or_create(project_code=payload["project_code"], defaults=payload)
            project_objects.append(project)

        for index, project in enumerate(project_objects, start=1):
            report, _ = Report.objects.get_or_create(
                project=project,
                title=f"{project.name} Quarterly Report",
                defaults={
                    "document_type": "Environmental Report",
                    "submission_notes": "Seeded demo report",
                    "uploaded_by": project.owner,
                    "status": "Analyzed" if project.status != "In Progress" else "Uploaded",
                },
            )
            result, _ = ComplianceResult.objects.get_or_create(
                project=project,
                report=report,
                defaults={
                    "overall_score": project.compliance_score,
                    "compliance_level": project.status,
                    "total_rules_checked": 12,
                    "rules_passed": max(3, round(project.compliance_score / 10)),
                    "rules_failed": max(1, 12 - max(3, round(project.compliance_score / 10))),
                    "critical_failures": 2 if project.status == "Critical" else 0,
                    "recommendations": project.key_findings,
                    "detailed_results": {"project": project.project_code},
                    "analyzed_by": project.owner,
                },
            )
            RuleResult.objects.get_or_create(
                compliance_result=result,
                rule_id=f"PARC-{index:03d}",
                defaults={
                    "rule_description": "Documentation completeness check",
                    "passed": project.compliance_score >= 70,
                    "score": project.compliance_score,
                    "criticality": "major",
                    "evidence_found": "Seeded evidence excerpt",
                    "failure_reason": "Follow-up needed" if project.compliance_score < 70 else "",
                    "recommendations": "Update the latest evidence package.",
                },
            )

        articles = [
            ("How to upload a mining report", "Use the upload page, select a project, and attach the file."),
            ("Understanding compliance score bands", "Compliant, Needs Review, In Progress, and Critical are the key score bands surfaced in the UI."),
            ("How role permissions work", "Admins see everything. Other users primarily see records they own or participate in."),
            ("Preparing documents before review", "Provide clear titles, project mapping, and notes before submitting."),
            ("Tracking action items after an audit", "Use the notifications and project detail pages to follow pending actions."),
        ]
        for title, body in articles:
            HelpArticle.objects.get_or_create(title=title, defaults={"body": body})

        for user in created_users.values():
            Notification.objects.get_or_create(
                user=user,
                title="Welcome to the integrated Aletheia workspace",
                defaults={
                    "message": "The frontend is now connected to real API endpoints.",
                    "category": "update",
                },
            )

        self.stdout.write(self.style.SUCCESS("Demo data seeded. Login password for all demo users: Password123!"))
