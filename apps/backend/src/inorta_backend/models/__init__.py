# models package — import all models so SQLAlchemy Base tracks every table
from inorta_backend.models.role import Role  # noqa: F401
from inorta_backend.models.user import User  # noqa: F401
from inorta_backend.models.category import Category  # noqa: F401
from inorta_backend.models.tag import Tag  # noqa: F401
from inorta_backend.models.media import Media  # noqa: F401
from inorta_backend.models.content import Content  # noqa: F401
from inorta_backend.models.content_category import ContentCategory  # noqa: F401
from inorta_backend.models.content_tag import ContentTag  # noqa: F401
from inorta_backend.models.menu import Menu  # noqa: F401
from inorta_backend.models.menu_item import MenuItem  # noqa: F401
from inorta_backend.models.settings import Setting  # noqa: F401
