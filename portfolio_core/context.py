from bio.models import Profile
from education.models import Education
from experience.models import Experience
from projects.models import Project
from skills.models import SkillCategory

NAV_ITEMS = (
    ("home", "01", "Home"),
    ("education", "02", "Education"),
    ("skills", "03", "Skills"),
    ("experience", "04", "Experience"),
    ("projects", "05", "Projects"),
)


def get_portfolio_context():
    profile = Profile.get_active()

    return {
        "profile": profile,
        "owner_name": profile.full_name if profile else "Portfolio",
        "nav_items": NAV_ITEMS,
        "education_list": Education.objects.all(),
        "skill_categories": SkillCategory.objects.prefetch_related("skills"),
        "experience_list": Experience.objects.all(),
        "projects": Project.objects.all(),
    }
