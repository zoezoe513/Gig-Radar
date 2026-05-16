from database import SessionLocal
from models import Job, Base
from database import engine

# Ensure tables are created
Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    
    # Check if database is already seeded to avoid duplicates
    if db.query(Job).count() > 0:
        print("Database already contains jobs. Skipping seed.")
        db.close()
        return

    jobs = [
        Job(
            title="React Developer",
            description="We are looking for a skilled React Developer to help build out our new customer portal. You will be responsible for creating reusable components and ensuring a smooth user experience.",
            requirements="React, TypeScript, Tailwind CSS, Next.js, API Integration, 2+ years experience.",
            location="Remote",
            salary="$40 - $60 / hr",
            posted_by="TechNova Inc."
        ),
        Job(
            title="Python Backend Engineer",
            description="Join our data infrastructure team to build scalable APIs and optimize database queries. You will work closely with the data science team.",
            requirements="Python, FastAPI, SQLAlchemy, PostgreSQL, Docker, Git.",
            location="New York, NY",
            salary="$50 - $70 / hr",
            posted_by="DataSync Solutions"
        ),
        Job(
            title="Barista",
            description="Seeking a friendly and energetic Barista for our downtown cafe. Responsibilities include making coffee, serving pastries, and providing excellent customer service.",
            requirements="Customer service, Espresso machine experience, punctuality, friendly attitude.",
            location="San Francisco, CA",
            salary="$18 - $22 / hr + Tips",
            posted_by="Morning Brew Cafe"
        ),
        Job(
            title="Retail Assistant",
            description="Looking for an enthusiastic Retail Assistant for our clothing boutique. You will assist customers, restock shelves, and handle checkout transactions.",
            requirements="Communication skills, retail experience, basic math, friendly personality.",
            location="Chicago, IL",
            salary="$16 - $18 / hr",
            posted_by="Urban Threads"
        ),
        Job(
            title="Delivery Driver",
            description="We need a reliable Delivery Driver for evening food deliveries. You must have your own vehicle and a clean driving record.",
            requirements="Valid driver's license, own vehicle, smartphone, good time management.",
            location="Austin, TX",
            salary="$20 - $25 / hr",
            posted_by="QuickBite Deliveries"
        )
    ]

    db.add_all(jobs)
    db.commit()
    print("Successfully seeded 5 mock jobs into the database!")
    db.close()

if __name__ == "__main__":
    seed_data()
