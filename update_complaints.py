from complaints.models import complaints
from garbage_management_system.ml_utils import check_garbage_severity

print("Fixing bad complaints")
bad_comps = complaints.objects.filter(category='Uncategorized - Image Error')
print(f'Found {bad_comps.count()} bad complaints.')

for c in bad_comps:
    ai = check_garbage_severity(c.evidence_image.path)
    c.category = ai.get('category', 'Uncategorized')
    c.severity = ai.get('severity', 0)
    c.reason = ai.get('reason', '')
    c.save()
    print(f"Updated {c.complaint_id}: {c.category} - {c.severity}")
