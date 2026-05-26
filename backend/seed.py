from sqlalchemy.orm import Session

from crud import create_project, get_projects
from database import SessionLocal
from schemas import ProjectCreate


SEED_PROJECTS = [
    {
        "title": "Aurum Bistro",
        "category": "Restaurant Website",
        "description": "A premium restaurant site built for reservations, menus, local SEO, and high-intent mobile traffic.",
        "image_url": "/assets/images/projects/aurum-bistro.webp",
        "technologies": ["HTML", "CSS", "JavaScript", "FastAPI", "PostgreSQL"],
        "live_url": "https://example.com/aurum-bistro",
    },
    {
        "title": "Nexa Realty",
        "category": "Real Estate Website",
        "description": "A polished property showcase with lead capture, neighborhood highlights, and conversion-focused listing pages.",
        "image_url": "/assets/images/projects/nexa-realty.webp",
        "technologies": ["HTML", "CSS", "JavaScript", "SEO"],
        "live_url": "https://example.com/nexa-realty",
    },
    {
        "title": "VoltEdge SaaS",
        "category": "Startup Landing Page",
        "description": "A fast startup landing page with sharp positioning, premium motion, pricing, and waitlist conversion.",
        "image_url": "/assets/images/projects/voltedge.webp",
        "technologies": ["HTML", "CSS", "JavaScript", "Analytics"],
        "live_url": "https://example.com/voltedge",
    },
]


def seed_projects(db: Session) -> None:
    if get_projects(db, limit=1):
        print("Seed skipped: projects already exist.")
        return

    for project in SEED_PROJECTS:
        create_project(db, ProjectCreate(**project))
    print(f"Seeded {len(SEED_PROJECTS)} projects.")


if __name__ == "__main__":
    session = SessionLocal()
    try:
        seed_projects(session)
    finally:
        session.close()
