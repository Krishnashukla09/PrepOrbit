from django.shortcuts import render


def upload_resume(request):

    result = None

    if request.method == "POST":

        result = """
ATS Score: 82%

Missing Skills:
- Docker
- Kubernetes
- AWS

Suggestions:
- Improve project descriptions
- Add measurable achievements
- Optimize resume keywords

Career Suggestions:
- Full Stack Development
- AI Engineering
- Cloud Computing
"""

    return render(
        request,
        'resume_upload.html',
        {'result': result}
    )