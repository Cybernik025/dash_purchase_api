from flask.views import MethodView
from flask_smorest import Blueprint
from schemas import ResponseSchema
from services.purchaseService import PurchaseService

blp = Blueprint("Purchases", __name__, description="Receive purchase ID")

@blp.route("/purchase/<string:purchase_id>")
class Purchase(MethodView):

    @blp.response(200, ResponseSchema)
    def get(self, purchase_id):

        purchase = PurchaseService.get_purchase_id(purchase_id)

        return purchase