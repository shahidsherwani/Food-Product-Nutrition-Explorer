from database.db import init_db
from database.products import (
    save_product,
    get_all_products,
    get_product_by_barcode,
    delete_product
)
from database.search_cache import (
    is_cache_valid,
    get_cached_results,
    save_search_cache
)
