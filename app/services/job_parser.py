from bs4 import BeautifulSoup
from app.models.schemas import JobInfo

def parse_job_from_html(url: str, html: str) -> JobInfo:
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else "Unknown title"
    body_text = soup.get_text(separator="\n")
    description = body_text[:5000]
    return JobInfo(
        title=title,
        company="Unknown company",
        location=None,
        description=description,
    )
