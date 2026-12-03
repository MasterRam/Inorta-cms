from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from typing import List

from inorta_backend.db.session import get_db
from inorta_backend.schemas.user import UserCreate, UserUpdate, UserResponse
from inorta_backend.services.user_service import UserService

from inorta_backend.schemas.role import RoleCreate, RoleUpdate, RoleResponse
from inorta_backend.services.role_service import RoleService

from inorta_backend.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
)
from inorta_backend.services.category_service import CategoryService

from inorta_backend.schemas.tag import TagCreate, TagUpdate, TagResponse
from inorta_backend.services.tag_service import TagService

from inorta_backend.schemas.media import MediaCreate, MediaUpdate, MediaResponse
from inorta_backend.services.media_service import MediaService

from inorta_backend.schemas.setting import SettingCreate, SettingUpdate, SettingResponse
from inorta_backend.services.setting_service import SettingService

from inorta_backend.schemas.menu import (
    MenuCreate,
    MenuUpdate,
    MenuResponse,
    MenuItemCreate,
    MenuItemUpdate,
    MenuItemResponse,
)
from inorta_backend.services.menu_service import MenuService

from inorta_backend.schemas.content import ContentCreate, ContentUpdate, ContentResponse
from inorta_backend.services.content_service import ContentService

router = APIRouter()


@router.get("/")
def read_root():
    return {"message": "Welcome to Inorta Backend API"}


@router.get("/health")
def health():
    return {"status": "ok", "service": "inorta-backend"}


# ---------------------------------------------------------------------------
# Role endpoints
# ---------------------------------------------------------------------------


@router.post("/roles", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    existing = RoleService.get_role_by_name(db, role.name)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Role already exists"
        )
    return RoleService.create_role(db, role)


@router.get("/roles", response_model=List[RoleResponse])
def get_roles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return RoleService.get_roles(db, skip=skip, limit=limit)


@router.get("/roles/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    role = RoleService.get_role_by_id(db, role_id)
    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Role not found"
        )
    return role


@router.put("/roles/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, role: RoleUpdate, db: Session = Depends(get_db)):
    updated = RoleService.update_role(db, role_id, role)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Role not found"
        )
    return updated


@router.delete("/roles/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(role_id: int, db: Session = Depends(get_db)):
    deleted = RoleService.delete_role(db, role_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Role not found"
        )
    return None


# ---------------------------------------------------------------------------
# Category endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/categories", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED
)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    existing = CategoryService.get_category_by_slug(db, category.slug)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category slug already exists",
        )
    return CategoryService.create_category(db, category)


@router.get("/categories", response_model=List[CategoryResponse])
def get_categories(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return CategoryService.get_categories(db, skip=skip, limit=limit)


@router.get("/categories/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = CategoryService.get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return category


@router.put("/categories/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int, category: CategoryUpdate, db: Session = Depends(get_db)
):
    updated = CategoryService.update_category(db, category_id, category)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return updated


@router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    deleted = CategoryService.delete_category(db, category_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return None


# ---------------------------------------------------------------------------
# Tag endpoints
# ---------------------------------------------------------------------------


@router.post("/tags", response_model=TagResponse, status_code=status.HTTP_201_CREATED)
def create_tag(tag: TagCreate, db: Session = Depends(get_db)):
    existing = TagService.get_tag_by_slug(db, tag.slug)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Tag slug already exists"
        )
    return TagService.create_tag(db, tag)


@router.get("/tags", response_model=List[TagResponse])
def get_tags(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return TagService.get_tags(db, skip=skip, limit=limit)


@router.get("/tags/{tag_id}", response_model=TagResponse)
def get_tag(tag_id: int, db: Session = Depends(get_db)):
    tag = TagService.get_tag_by_id(db, tag_id)
    if not tag:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return tag


@router.put("/tags/{tag_id}", response_model=TagResponse)
def update_tag(tag_id: int, tag: TagUpdate, db: Session = Depends(get_db)):
    updated = TagService.update_tag(db, tag_id, tag)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return updated


@router.delete("/tags/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    deleted = TagService.delete_tag(db, tag_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return None


# ---------------------------------------------------------------------------
# Media endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/media", response_model=MediaResponse, status_code=status.HTTP_201_CREATED
)
def create_media(media: MediaCreate, db: Session = Depends(get_db)):
    return MediaService.create_media(db, media)


@router.get("/media", response_model=List[MediaResponse])
def get_media(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return MediaService.get_media(db, skip=skip, limit=limit)


@router.get("/media/{media_id}", response_model=MediaResponse)
def get_media_item(media_id: int, db: Session = Depends(get_db)):
    item = MediaService.get_media_by_id(db, media_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Media not found"
        )
    return item


@router.put("/media/{media_id}", response_model=MediaResponse)
def update_media(media_id: int, media: MediaUpdate, db: Session = Depends(get_db)):
    updated = MediaService.update_media(db, media_id, media)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Media not found"
        )
    return updated


@router.delete("/media/{media_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_media(media_id: int, db: Session = Depends(get_db)):
    deleted = MediaService.delete_media(db, media_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Media not found"
        )
    return None


# ---------------------------------------------------------------------------
# Settings endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/settings", response_model=SettingResponse, status_code=status.HTTP_201_CREATED
)
def create_setting(setting: SettingCreate, db: Session = Depends(get_db)):
    existing = SettingService.get_setting_by_key(db, setting.key)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Setting key already exists"
        )
    return SettingService.create_setting(db, setting)


@router.get("/settings", response_model=List[SettingResponse])
def get_settings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return SettingService.get_settings(db, skip=skip, limit=limit)


@router.get("/settings/{setting_id}", response_model=SettingResponse)
def get_setting(setting_id: int, db: Session = Depends(get_db)):
    item = SettingService.get_setting_by_id(db, setting_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Setting not found"
        )
    return item


@router.put("/settings/{setting_id}", response_model=SettingResponse)
def update_setting(
    setting_id: int, setting: SettingUpdate, db: Session = Depends(get_db)
):
    updated = SettingService.update_setting(db, setting_id, setting)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Setting not found"
        )
    return updated


@router.delete("/settings/{setting_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_setting(setting_id: int, db: Session = Depends(get_db)):
    deleted = SettingService.delete_setting(db, setting_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Setting not found"
        )
    return None


# ---------------------------------------------------------------------------
# Menu endpoints
# ---------------------------------------------------------------------------


@router.post("/menus", response_model=MenuResponse, status_code=status.HTTP_201_CREATED)
def create_menu(menu: MenuCreate, db: Session = Depends(get_db)):
    return MenuService.create_menu(db, menu)


@router.get("/menus", response_model=List[MenuResponse])
def get_menus(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return MenuService.get_menus(db, skip=skip, limit=limit)


@router.get("/menus/{menu_id}", response_model=MenuResponse)
def get_menu(menu_id: int, db: Session = Depends(get_db)):
    item = MenuService.get_menu_by_id(db, menu_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Menu not found"
        )
    return item


@router.put("/menus/{menu_id}", response_model=MenuResponse)
def update_menu(menu_id: int, menu: MenuUpdate, db: Session = Depends(get_db)):
    updated = MenuService.update_menu(db, menu_id, menu)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Menu not found"
        )
    return updated


@router.delete("/menus/{menu_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_menu(menu_id: int, db: Session = Depends(get_db)):
    deleted = MenuService.delete_menu(db, menu_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Menu not found"
        )
    return None


# ---------------------------------------------------------------------------
# Menu item endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/menu-items", response_model=MenuItemResponse, status_code=status.HTTP_201_CREATED
)
def create_menu_item(item: MenuItemCreate, db: Session = Depends(get_db)):
    return MenuService.create_menu_item(db, item)


@router.get("/menu-items", response_model=List[MenuItemResponse])
def get_menu_items(
    menu_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
):
    return MenuService.get_menu_items(db, menu_id, skip, limit)


@router.get("/menu-items/{item_id}", response_model=MenuItemResponse)
def get_menu_item(item_id: int, db: Session = Depends(get_db)):
    item = MenuService.get_menu_item_by_id(db, item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found"
        )
    return item


@router.put("/menu-items/{item_id}", response_model=MenuItemResponse)
def update_menu_item(item_id: int, item: MenuItemUpdate, db: Session = Depends(get_db)):
    updated = MenuService.update_menu_item(db, item_id, item)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found"
        )
    return updated


@router.delete("/menu-items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_menu_item(item_id: int, db: Session = Depends(get_db)):
    deleted = MenuService.delete_menu_item(db, item_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found"
        )
    return None


# ---------------------------------------------------------------------------
# Content endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/contents", response_model=ContentResponse, status_code=status.HTTP_201_CREATED
)
def create_content(content: ContentCreate, db: Session = Depends(get_db)):
    existing = ContentService.get_content_by_slug(db, content.slug)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Content slug already exists",
        )
    try:
        return ContentService.create_content(db, content)
    except IntegrityError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create content: invalid or conflicting data",
        ) from exc


@router.get("/contents", response_model=List[ContentResponse])
def get_contents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return ContentService.get_contents(db, skip=skip, limit=limit)


@router.get("/contents/{content_id}", response_model=ContentResponse)
def get_content(content_id: int, db: Session = Depends(get_db)):
    item = ContentService.get_content_by_id(db, content_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Content not found"
        )
    return item


@router.put("/contents/{content_id}", response_model=ContentResponse)
def update_content(
    content_id: int, content: ContentUpdate, db: Session = Depends(get_db)
):
    try:
        updated = ContentService.update_content(db, content_id, content)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not update content: invalid or conflicting data",
        ) from exc
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Content not found"
        )
    return updated


@router.delete("/contents/{content_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_content(content_id: int, db: Session = Depends(get_db)):
    deleted = ContentService.delete_content(db, content_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Content not found"
        )
    return None


# ---------------------------------------------------------------------------
# User CRUD endpoints
# ---------------------------------------------------------------------------


@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user"""
    existing_user = UserService.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered"
        )
    return UserService.create_user(db, user)


@router.get("/users", response_model=List[UserResponse])
def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all users with pagination"""
    return UserService.get_users(db, skip=skip, limit=limit)


@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = UserService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user


@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    """Update user by ID"""
    updated_user = UserService.update_user(db, user_id, user)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return updated_user


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Delete user by ID"""
    deleted = UserService.delete_user(db, user_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return None
