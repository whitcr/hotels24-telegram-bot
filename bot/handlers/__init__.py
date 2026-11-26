from .subscription import router as subscription_router
from .start import router as start_router
from .auth import router as auth_router
from .bookings import router as bookings_router
from .menu import router as menu_router

# Order: subscription first — its deep-link /start (payload) must win over the plain /start;
# state-filtered auth handlers and data-filtered callbacks don't collide.
routers = [subscription_router, start_router, auth_router, bookings_router, menu_router]
