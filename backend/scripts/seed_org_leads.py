# ============================================================
# SalesOS AI — Populate Organization with Demo Pipeline Data
# ============================================================

import asyncio
import sys
from datetime import UTC, datetime, timedelta
from uuid import uuid4

sys.path.insert(0, ".")

async def seed_org_data():
    from app.core.security import hash_password
    from app.db.session import async_session_factory
    from app.models.activity import Activity
    from app.models.company import Company
    from app.models.lead import Lead, LeadScore
    from app.models.meeting import Meeting
    from app.models.organization import Organization
    from app.models.user import User
    from sqlalchemy import select

    print("[SEED] Starting seed for organizations...")

    async with async_session_factory() as session:
        # Fetch all organizations
        result = await session.execute(select(Organization))
        orgs = result.scalars().all()

        if not orgs:
            print("[ERROR] No organizations found in database.")
            return

        for org in orgs:
            print(f"\nProcessing Org: {org.name} (id={org.id})")

            # Check existing leads count
            leads_res = await session.execute(
                select(Lead).where(Lead.organization_id == org.id)
            )
            existing_leads = leads_res.scalars().all()
            if existing_leads:
                print(f"  Org already has {len(existing_leads)} leads. Skipping.")
                continue

            # Fetch or create users for this org
            users_res = await session.execute(
                select(User).where(User.organization_id == org.id)
            )
            org_users = users_res.scalars().all()

            admin_user = org_users[0] if org_users else None
            pw_hash = hash_password("Demo1234!")

            # Add sales reps if needed
            rep1 = User(
                id=uuid4(),
                organization_id=org.id,
                email=f"emily.rodriguez@{org.slug or 'salesos'}.ai",
                password_hash=pw_hash,
                first_name="Emily",
                last_name="Rodriguez",
                role="sales_rep",
            )
            rep2 = User(
                id=uuid4(),
                organization_id=org.id,
                email=f"marcus.johnson@{org.slug or 'salesos'}.ai",
                password_hash=pw_hash,
                first_name="Marcus",
                last_name="Johnson",
                role="sales_rep",
            )
            session.add_all([rep1, rep2])
            await session.flush()

            reps = [u for u in [admin_user, rep1, rep2] if u is not None]

            # Create sample companies
            companies_info = [
                ("Stripe", "stripe.com", "Financial Technology", "5000-10000", "$1B+", "San Francisco, CA"),
                ("Shopify", "shopify.com", "E-Commerce Infrastructure", "10000+", "$5B+", "Ottawa, Canada"),
                ("Notion", "notion.so", "Productivity Software", "500-1000", "$100M+", "San Francisco, CA"),
                ("Figma", "figma.com", "Design Software", "1000-5000", "$500M+", "San Francisco, CA"),
                ("Linear", "linear.app", "Project Management", "50-100", "$20M+", "San Francisco, CA"),
                ("Vercel", "vercel.com", "Cloud Infrastructure", "500-1000", "$100M+", "San Francisco, CA"),
                ("Retool", "retool.com", "Developer Tools", "200-500", "$50M+", "San Francisco, CA"),
                ("Snowflake", "snowflake.com", "Data Cloud", "5000-10000", "$2B+", "Bozeman, MT"),
            ]

            company_map = {}
            for name, domain, ind, emp, rev, loc in companies_info:
                comp = Company(
                    id=uuid4(),
                    organization_id=org.id,
                    name=name,
                    domain=domain,
                    industry=ind,
                    employee_range=emp,
                    annual_revenue=rev,
                    location=loc,
                    tags=["saas", "high-intent"],
                )
                session.add(comp)
                company_map[name] = comp

            await session.flush()

            # Now create 15 leads across different stages
            now = datetime.now(UTC)
            raw_leads = [
                {
                    "first_name": "Alex", "last_name": "Rivera", "email": "alex.rivera@stripe.com",
                    "company": "Stripe", "job_title": "CTO", "status": "qualified",
                    "priority": "critical", "source": "website", "rep": reps[0], "days_ago": 24,
                    "score": 94, "intent": "demo_request", "urgency": "immediate",
                },
                {
                    "first_name": "Jordan", "last_name": "Kim", "email": "jordan.kim@shopify.com",
                    "company": "Shopify", "job_title": "VP of Revenue Operations", "status": "meeting_booked",
                    "priority": "high", "source": "referral", "rep": reps[1 % len(reps)], "days_ago": 20,
                    "score": 88, "intent": "pricing", "urgency": "this_week",
                },
                {
                    "first_name": "Taylor", "last_name": "Nguyen", "email": "taylor@notion.so",
                    "company": "Notion", "job_title": "Head of SalesOps", "status": "contacted",
                    "priority": "high", "source": "linkedin", "rep": reps[2 % len(reps)], "days_ago": 18,
                    "score": 82, "intent": "evaluation", "urgency": "this_month",
                },
                {
                    "first_name": "Casey", "last_name": "Park", "email": "casey.park@figma.com",
                    "company": "Figma", "job_title": "Director of Sales", "status": "converted",
                    "priority": "critical", "source": "website", "rep": reps[0], "days_ago": 16,
                    "score": 96, "intent": "demo_request", "urgency": "immediate",
                },
                {
                    "first_name": "Morgan", "last_name": "Davis", "email": "morgan@linear.app",
                    "company": "Linear", "job_title": "Engineering Manager", "status": "qualified",
                    "priority": "medium", "source": "website", "rep": reps[1 % len(reps)], "days_ago": 14,
                    "score": 75, "intent": "general", "urgency": "this_quarter",
                },
                {
                    "first_name": "Riley", "last_name": "Thompson", "email": "riley@vercel.com",
                    "company": "Vercel", "job_title": "Staff Platform Engineer", "status": "contacted",
                    "priority": "medium", "source": "webinar", "rep": reps[2 % len(reps)], "days_ago": 12,
                    "score": 68, "intent": "evaluation", "urgency": "this_month",
                },
                {
                    "first_name": "Sam", "last_name": "Lee", "email": "sam.lee@retool.com",
                    "company": "Retool", "job_title": "VP of Engineering", "status": "meeting_booked",
                    "priority": "high", "source": "referral", "rep": reps[0], "days_ago": 10,
                    "score": 89, "intent": "demo_request", "urgency": "this_week",
                },
                {
                    "first_name": "Chris", "last_name": "Vance", "email": "cvance@snowflake.com",
                    "company": "Snowflake", "job_title": "Enterprise Architect", "status": "converted",
                    "priority": "critical", "source": "website", "rep": reps[1 % len(reps)], "days_ago": 8,
                    "score": 91, "intent": "pricing", "urgency": "immediate",
                },
                {
                    "first_name": "Devin", "last_name": "Cole", "email": "devin@acmecorp.io",
                    "company": None, "job_title": "Founder & CEO", "status": "new",
                    "priority": "high", "source": "website", "rep": reps[0], "days_ago": 4,
                    "score": 79, "intent": "demo_request", "urgency": "this_week",
                },
                {
                    "first_name": "Priya", "last_name": "Sharma", "email": "priya.s@techcloud.net",
                    "company": None, "job_title": "Chief Revenue Officer", "status": "new",
                    "priority": "critical", "source": "referral", "rep": reps[2 % len(reps)], "days_ago": 3,
                    "score": 87, "intent": "pricing", "urgency": "immediate",
                },
                {
                    "first_name": "Marcus", "last_name": "Aurelius", "email": "marcus@romeops.com",
                    "company": None, "job_title": "Head of Growth", "status": "new",
                    "priority": "medium", "source": "linkedin", "rep": None, "days_ago": 2,
                    "score": 65, "intent": "general", "urgency": "this_month",
                },
                {
                    "first_name": "Elena", "last_name": "Rostova", "email": "elena@hypergrowth.co",
                    "company": None, "job_title": "Senior SDR Manager", "status": "qualified",
                    "priority": "high", "source": "cold_outreach", "rep": reps[1 % len(reps)], "days_ago": 1,
                    "score": 83, "intent": "evaluation", "urgency": "this_week",
                },
                {
                    "first_name": "Lucas", "last_name": "Meyer", "email": "lucas@berlinfintech.de",
                    "company": None, "job_title": "Director of IT", "status": "disqualified",
                    "priority": "none", "source": "website", "rep": None, "days_ago": 15,
                    "score": 25, "intent": "general", "urgency": "unknown",
                },
                {
                    "first_name": "Zoe", "last_name": "Kowalski", "email": "zoe@studenthub.edu",
                    "company": None, "job_title": "Student Intern", "status": "disqualified",
                    "priority": "none", "source": "website", "rep": None, "days_ago": 19,
                    "score": 10, "intent": "unknown", "urgency": "unknown",
                },
                {
                    "first_name": "David", "last_name": "Hahn", "email": "david.hahn@venture.org",
                    "company": None, "job_title": "Associate", "status": "contacted",
                    "priority": "low", "source": "cold_outreach", "rep": reps[0], "days_ago": 6,
                    "score": 52, "intent": "general", "urgency": "this_quarter",
                },
            ]

            created_leads = []
            for item in raw_leads:
                created_date = now - timedelta(days=item["days_ago"])
                company_obj = company_map.get(item["company"]) if item["company"] else None

                lead = Lead(
                    id=uuid4(),
                    organization_id=org.id,
                    company_id=company_obj.id if company_obj else None,
                    assigned_to=item["rep"].id if item["rep"] else None,
                    email=item["email"],
                    first_name=item["first_name"],
                    last_name=item["last_name"],
                    job_title=item["job_title"],
                    status=item["status"],
                    priority=item["priority"],
                    source=item["source"],
                    created_at=created_date,
                    updated_at=created_date,
                )
                session.add(lead)
                created_leads.append((lead, item))

            await session.flush()

            # Add lead scores
            for lead, item in created_leads:
                ls = LeadScore(
                    id=uuid4(),
                    lead_id=lead.id,
                    organization_id=org.id,
                    score=item["score"],
                    priority=item["priority"],
                    intent=item["intent"],
                    urgency=item["urgency"],
                    confidence=0.88,
                    created_at=lead.created_at + timedelta(minutes=5),
                )
                session.add(ls)

            # Add activities
            for lead, item in created_leads[:10]:
                a1 = Activity(
                    id=uuid4(),
                    organization_id=org.id,
                    lead_id=lead.id,
                    activity_type="lead_created",
                    title=f"[INBOUND] New lead registered from {item['source']}",
                    description=f"{item['first_name']} {item['last_name']} submitted interest in SalesOS AI platform.",
                    is_ai_generated=False,
                    created_at=lead.created_at,
                )
                a2 = Activity(
                    id=uuid4(),
                    organization_id=org.id,
                    lead_id=lead.id,
                    activity_type="qualification_completed",
                    title=f"[AI] BANT Qualification Score: {item['score']}/100",
                    description=f"AI Qualification Agent evaluated ICP fit, urgency={item['urgency']}, intent={item['intent']}.",
                    is_ai_generated=True,
                    created_at=lead.created_at + timedelta(minutes=6),
                )
                session.add_all([a1, a2])

            # Add meetings
            meetings = [
                (created_leads[1][0], reps[0], "Platform Demo & Architecture Review — Shopify", "demo", "confirmed", 2),
                (created_leads[6][0], reps[1 % len(reps)], "Discovery Call — Retool Platform Integration", "discovery", "confirmed", 4),
                (created_leads[3][0], reps[0], "Executive Strategy & Contract Review — Figma", "follow_up", "completed", -3),
            ]

            for m_lead, m_host, m_title, m_type, m_status, days_offset in meetings:
                meeting = Meeting(
                    id=uuid4(),
                    organization_id=org.id,
                    lead_id=m_lead.id,
                    host_user_id=m_host.id,
                    title=m_title,
                    meeting_type=m_type,
                    status=m_status,
                    scheduled_at=now + timedelta(days=days_offset),
                    duration_minutes=45,
                    timezone="Asia/Kolkata",
                )
                session.add(meeting)

            await session.commit()
            print(f"  [SUCCESS] Seeded {len(created_leads)} leads, {len(companies_info)} companies, and 3 meetings for {org.name}!")

    print("\n[COMPLETE] All organizations now have demo pipeline data.")

if __name__ == "__main__":
    asyncio.run(seed_org_data())
