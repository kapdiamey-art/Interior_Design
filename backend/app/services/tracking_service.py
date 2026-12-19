"""Shared item-tracking population helper."""
import datetime
from sqlalchemy.orm import Session
from ..models import ItemTracking, Project, VendorAssignment


def populate_default_tracking(project_id: str, project: Project, db: Session):
    """Create initial ItemTracking rows for a project from its rooms or BHK defaults."""
    trackings = []
    for room in project.rooms:
        for item in room.items:
            va = db.query(VendorAssignment).filter(
                VendorAssignment.project_id == project_id,
                VendorAssignment.item_id == item.id,
            ).first()

            initial_status = "ordered"
            if va and va.status:
                initial_status = va.status.lower()
                if initial_status in ["received_order", "assigned"]:
                    initial_status = "ordered"

            track = ItemTracking(
                project_id=project_id,
                room_name=room.room_type,
                item_name=item.product.name if item.product else "Furniture Item",
                product_id=item.product_id,
                vendor_status="ORDERED",
                technician_status="NOT_RECEIVED",
                photos=[],
                status=initial_status,
                expected_date=(datetime.datetime.utcnow() + datetime.timedelta(days=14)).strftime("%Y-%m-%d"),
                actual_date="",
                remarks="",
            )
            db.add(track)
            trackings.append(track)

    if not trackings:
        default_items = [
            ("Hall", "Velvet Sofa"),
            ("Hall", "TV Unit"),
            ("Bedroom", "King Size Bed"),
            ("Bedroom", "Wardrobe"),
            ("Kitchen", "Modular Cabinets"),
            ("Kitchen", "Granite Counter"),
        ]
        for room_name, item_name in default_items:
            track = ItemTracking(
                project_id=project_id,
                room_name=room_name,
                item_name=item_name,
                vendor_status="ORDERED",
                technician_status="NOT_RECEIVED",
                photos=[],
                status="ordered",
                expected_date=(datetime.datetime.utcnow() + datetime.timedelta(days=14)).strftime("%Y-%m-%d"),
                actual_date="",
                remarks="",
            )
            db.add(track)
            trackings.append(track)

    db.commit()
    return db.query(ItemTracking).filter(ItemTracking.project_id == project_id).all()
