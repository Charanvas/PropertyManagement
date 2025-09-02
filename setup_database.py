import os
import sys
from app import create_app
from models import db, Agent, Property, BuyerRequest

def setup_sqlite_database():
    """Setup SQLite database with initial data"""
    
    print("🚀 Starting SQLite Database Setup...")
    print("-" * 50)
    
    # Create Flask app
    app = create_app()
    
    with app.app_context():
        # Create instance directory if it doesn't exist
        instance_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance')
        if not os.path.exists(instance_path):
            os.makedirs(instance_path)
            print(f"✅ Created instance directory at: {instance_path}")
        
        # Database file path
        db_path = os.path.join(instance_path, 'realestate.db')
        
        # Check if database already exists
        if os.path.exists(db_path):
            response = input(f"\n⚠️  Database already exists at {db_path}\n   Do you want to reset it? (yes/no): ")
            if response.lower() != 'yes':
                print("❌ Setup cancelled.")
                return
            else:
                # Drop all tables
                db.drop_all()
                print("✅ Existing tables dropped.")
        
        # Create all tables
        print("\n📊 Creating database tables...")
        db.create_all()
        
        # Verify tables were created
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        print(f"✅ Created tables: {', '.join(tables)}")
        
        # Add sample data
        print("\n📝 Adding sample data...")
        
        # Create admin account
        admin = Agent(
            name="Admin User",
            email="admin@realestate.com",
            phone="9876543210",
            agency_name="RealEstate Hub"
        )
        admin.set_password("admin123")
        db.session.add(admin)
        
        # Create sample agent
        agent1 = Agent(
            name="John Doe",
            email="john@example.com",
            phone="9876543211",
            agency_name="Premium Properties"
        )
        agent1.set_password("password123")
        db.session.add(agent1)
        
        # Commit agents
        db.session.commit()
        print("✅ Created 2 sample agents")
        
        # Create sample properties
        property1 = Property(
            agent_id=agent1.id,
            title="Luxury 3BHK Apartment in Banjara Hills",
            property_type="apartment",
            listing_type="sale",
            area="Banjara Hills",
            price=8500000,
            bedrooms=3,
            bathrooms=2,
            square_feet=1800,
            amenities="Swimming Pool, Gym, Parking, 24/7 Security",
            description="Beautiful apartment with modern amenities",
            address="Road No. 12, Banjara Hills, Hyderabad"
        )
        
        property2 = Property(
            agent_id=agent1.id,
            title="4BHK Villa in Jubilee Hills",
            property_type="villa",
            listing_type="sale",
            area="Jubilee Hills",
            price=25000000,
            bedrooms=4,
            bathrooms=4,
            square_feet=3500,
            amenities="Private Garden, Swimming Pool, Parking",
            description="Spacious villa in prime location",
            address="Road No. 36, Jubilee Hills, Hyderabad"
        )
        
        db.session.add(property1)
        db.session.add(property2)
        print("✅ Created 2 sample properties")
        
        # Create sample buyer requests
        buyer1 = BuyerRequest(
            agent_id=agent1.id,
            client_name="Rahul Sharma",
            client_phone="9876543212",
            property_type="apartment",
            area_preference="Banjara Hills",
            budget_min=7000000,
            budget_max=10000000,
            bedrooms_min=3,
            bathrooms_min=2,
            amenities_required="Parking, Gym, Security"
        )
        
        db.session.add(buyer1)
        db.session.commit()
        print("✅ Created 1 sample buyer request")
        
        # Final summary
        print("\n" + "="*50)
        print("✅ SQLite Database Setup Completed Successfully!")
        print("="*50)
        print(f"\n📁 Database Location: {db_path}")
        print(f"📊 Database Size: {os.path.getsize(db_path) / 1024:.2f} KB")
        print("\n🔐 Login Credentials:")
        print("   Admin Account:")
        print("     Email: admin@realestate.com")
        print("     Password: admin123")
        print("\n   Agent Account:")
        print("     Email: john@example.com")
        print("     Password: password123")
        print("\n🚀 Run 'python app.py' to start the application!")

if __name__ == "__main__":
    try:
        setup_sqlite_database()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)