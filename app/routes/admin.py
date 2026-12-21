
from flask import Blueprint


admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


@admin_bp.route("/status", methods=["GET"])
def admin_status():

    return {
        "status": "success",
        "message": "Admin module is ready."
    }, 200
  
