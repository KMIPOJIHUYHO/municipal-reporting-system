from django.shortcuts import render, get_object_or_404
from reports.models import IssueReport

# TRACKER VIEW — Shows the status of a specific issue
def track_issue(request, ref):
    issue = get_object_or_404(IssueReport, reference=ref)

    # These are the 4 stages an issue moves through
    steps = ['pending', 'acknowledged', 'in_progress', 'resolved']

    # Find which step we are currently on
    current_index = steps.index(issue.status) if issue.status in steps else 0

    return render(request, 'tracker/track_issue.html', {
        'issue':         issue,
        'steps':         steps,
        'current_index': current_index,
    })