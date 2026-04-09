from django.shortcuts import render, redirect
from .forms import IssueReportForm
from .models import IssueReport

# VIEW 1 — Home page
# Shows the 4 category tiles and the recent issues table
def home(request):
    recent_issues = IssueReport.objects.order_by('-submitted_at')[:10]
    return render(request, 'reports/home.html', {
        'recent_issues': recent_issues
    })

# VIEW 2 — Submit a report
# Shows the form and saves it to the database when submitted
def submit_report(request):
    if request.method == 'POST':
        form = IssueReportForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save()
            return redirect('track_issue', ref=issue.reference)
    else:
        form = IssueReportForm()
        category = request.GET.get('category', '')
        if category:
            form.initial['category'] = category
    return render(request, 'reports/submit_report.html', {
        'form': form
    })

# VIEW 3 — Handle the reference number search from the home page
def track_search(request):
    ref = request.GET.get('ref', '').strip().upper()
    if ref:
        return redirect('track_issue', ref=ref)
    return redirect('home')