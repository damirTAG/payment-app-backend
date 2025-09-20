from routes.payment    import router as payment_routes
from routes.product    import router as product_routes
from routes.users      import router as user_routes
from routes.orders     import router as order_routes
from routes.webhooks   import router as webhook_routes

__all__ = [
    'payment_routes', 
    'product_routes', 
    'user_routes', 
    'order_routes', 
    'webhook_routes'
]

import importlib
import pkgutil

def include_routers(app) -> None:
    package_name = __name__ 

    for _, module_name, is_pkg in pkgutil.iter_modules(__path__):
        if is_pkg:
            continue

        module = importlib.import_module(f"{package_name}.{module_name}")

        router = getattr(module, "router", None)
        if router:
            app.include_router(router)