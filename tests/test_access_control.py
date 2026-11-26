from backend.app.services.user_loader import get_user
from backend.app.services.metadata_loader import get_document_metadata
from backend.app.services.access_control import can_access_document

# Load users
rao = get_user("adv.rao")
khan = get_user("adv.khan")
general_counsel = get_user("gc.sharma")

# Load documents
falcon_doc = get_document_metadata("VLH-MTR-017")
arbitration_doc = get_document_metadata("VLH-MTR-031")
general_doc = get_document_metadata("VLH-GEN-002")

# Test access permissions
print("Rao -> Falcon:", can_access_document(rao, falcon_doc))
print("Rao -> Arbitration:", can_access_document(rao, arbitration_doc))
print("Khan -> Arbitration:", can_access_document(khan, arbitration_doc))
print("General Counsel -> Arbitration:", can_access_document(general_counsel, arbitration_doc))
print("Rao -> General document:", can_access_document(rao, general_doc))