HOMEPAGE = "https://paperbanana.dev"
DOCUMENTATION = "https://paperbanana.dev/docs"
PACKAGE = "paperbanana-dev"
REPOSITORY = "https://github.com/youram470-art/paperbanana-dev-python"
LOCAL_REPOSITORY = "/Users/mac/Documents/code/paperbanana"
CONTENT_PATH = "content"
APP_PATH = "src/app"
FOCUS = "AI academic drawing, research visuals, and paper-ready diagram generation workflows"


def hello() -> str:
    return "hello from paperbanana.dev"


def get_site_info() -> dict:
    return {
        "name": "Paper Banana",
        "domain": "paperbanana.dev",
        "homepage": HOMEPAGE,
        "documentation": DOCUMENTATION,
        "package": PACKAGE,
        "repository": REPOSITORY,
        "local_repository": LOCAL_REPOSITORY,
        "content_path": CONTENT_PATH,
        "app_path": APP_PATH,
        "focus": FOCUS,
    }
