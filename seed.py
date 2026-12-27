"""Create the tables and add sample data. Does nothing if customers already exist."""
from sqlmodel import Session, select

from database import Customer, Order, create_tables, engine

SAMPLES = [
    ("Aarav Sharma", "aarav@example.com", "Wireless Mouse, USB-C Cable", 1499.00, "Delivered"),
    ("Priya Patel", "priya@example.com", "Mechanical Keyboard", 4500.00, "Shipped"),
    ("Rohan Verma", "rohan@example.com", "Laptop Stand, Webcam", 3250.00, "Pending"),
]


def seed():
    create_tables()
    with Session(engine) as session:
        if session.exec(select(Customer)).first():
            print("The database already has customers, so nothing was added.")
            return
        for name, email, item, amount, status in SAMPLES:
            customer = Customer(name=name, email=email)
            session.add(customer)
            session.flush()  # sends the insert, so Postgres fills in customer.id
            session.add(
                Order(customer_id=customer.id, item=item, amount=amount, status=status)
            )
        session.commit()
        print(f"Added {len(SAMPLES)} customers and {len(SAMPLES)} orders.")


if __name__ == "__main__":
    seed()
