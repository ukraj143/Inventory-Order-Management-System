from app.schemas.auth import LoginRequest, Token, RegisterRequest
from app.schemas.user import UserResponse, UserProfileUpdate, ChangePassword
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.schemas.inventory import (
    InventoryCreate,
    InventoryUpdate,
    StockUpdate,
    InventoryResponse,
)
from app.schemas.order import (
    OrderCreate,
    OrderResponse,
    OrderStatusResponse,
)
from app.schemas.payment import (
    PaymentCreate,
    PaymentResponse,
)
from app.schemas.review import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse,
)
from app.schemas.notification import (
    NotificationResponse,
)
from app.schemas.dashboard import (
    AdminDashboardResponse,
    StaffDashboardResponse,
    CustomerDashboardResponse,
)